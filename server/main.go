package server

import (
	"net/http"

	"github.com/labstack/echo/v4"
	"github.com/labstack/echo/v4/middleware"
)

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

	err := e.Start(":8080")
	if err != nil {
		e.Logger.Fatal(err)
	}
}
