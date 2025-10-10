package main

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

func sendWs(sm *SceneManager) error {
	mu.Lock()
	defer mu.Unlock()

	if conn != nil {
		data := WsResponse{
			Scenes: sm.Scenes,
			Index:  sm.Index,
		}
		return conn.WriteJSON(data)
	}
	return nil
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

		err := sendWs(sm)
		if err != nil {
			return c.JSON(http.StatusInternalServerError, map[string]string{"error": "Failed to send WebSocket message"})
		}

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

		err := sendWs(sm)
		if err != nil {
			return c.JSON(http.StatusInternalServerError, map[string]string{"error": "Failed to send WebSocket message"})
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

		err := sendWs(sm)
		if err != nil {
			return c.JSON(http.StatusInternalServerError, map[string]string{"error": "Failed to send WebSocket message"})
		}

		return c.NoContent(http.StatusOK)
	})

	e.GET("/ws", wsHandler)

	e.Logger.Fatal(e.Start(":8080"))
}
