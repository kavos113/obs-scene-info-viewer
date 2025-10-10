package server

import (
	"net/http"
	"sync"

	"github.com/gorilla/websocket"
	"github.com/labstack/echo/v4"
	"github.com/labstack/echo/v4/middleware"
)

var (
	upgrader = websocket.Upgrader{
		CheckOrigin: func(r *http.Request) bool {
			return true
		},
	}
	conn *websocket.Conn
	mu   sync.Mutex
)

func wsHandler(c echo.Context) error {
	ws, err := upgrader.Upgrade(c.Response(), c.Request(), nil)
	if err != nil {
		return err
	}

	mu.Lock()
	conn = ws
	mu.Unlock()

	defer func() {
		mu.Lock()
		conn = nil
		mu.Unlock()
		ws.Close()
	}()

	for {
		if _, _, err := ws.ReadMessage(); err != nil {
			break
		}
	}

	return nil
}

type WsResponse struct {
	Scenes []Scene `json:"scenes"`
	Index  int     `json:"index"`
}

func main() {
	e := echo.New()
	e.Use(middleware.Logger())

	sm := NewSceneManager()

	e.GET("/scenes", func(c echo.Context) error {
		return c.JSON(http.StatusOK, sm.Scenes)
	})

	e.POST("/scenes", func(c echo.Context) error {
		var scenes []Scene
		if err := c.Bind(&scenes); err != nil {
			return c.JSON(http.StatusBadRequest, map[string]string{"error": "Invalid request"})
		}
		sm.SetScenes(scenes)
		return c.NoContent(http.StatusOK)
	})

	e.POST("/scene/next", func(c echo.Context) error {
		var req struct {
			Name string `json:"name"`
		}
		if err := c.Bind(&req); err != nil || req.Name == "" {
			return c.JSON(http.StatusBadRequest, map[string]string{"error": "Invalid request"})
		}
		sm.NextScene(req.Name)

		mu.Lock()
		defer mu.Unlock()

		if conn != nil {
			data := WsResponse{
				Scenes: sm.Scenes,
				Index:  sm.Index,
			}
			if err := conn.WriteJSON(data); err != nil {
				return c.JSON(http.StatusInternalServerError, map[string]string{"error": "Failed to notify clients"})
			}
		}

		return c.NoContent(http.StatusOK)
	})

	e.POST("/scene/index", func(c echo.Context) error {
		var req struct {
			Index int `json:"index"`
		}
		if err := c.Bind(&req); err != nil {
			return c.JSON(http.StatusBadRequest, map[string]string{"error": "Invalid request"})
		}
		sm.SetIndex(req.Index)
		return c.NoContent(http.StatusOK)
	})

	e.GET("/ws", wsHandler)

	e.Logger.Fatal(e.Start(":8080"))
}
