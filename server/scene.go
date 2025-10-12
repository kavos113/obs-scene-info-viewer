package main

type Scene struct {
	Name     string `json:"name"`
	Duration int    `json:"duration"` // seconds
	IsShow   bool   `json:"is_show"`
}

type SceneManager struct {
	Scenes []Scene
	Index  int
}

func NewSceneManager() *SceneManager {
	return &SceneManager{
		Scenes: []Scene{},
		Index:  0,
	}
}

func (sm *SceneManager) SetScenes(scenes []Scene) {
	sm.Scenes = scenes
	sm.Index = 0
}

func (sm *SceneManager) GetCurrentScene() *Scene {
	if len(sm.Scenes) == 0 {
		return nil
	}
	return &sm.Scenes[sm.Index]
}

func (sm *SceneManager) NextScene(name string) {
	for range sm.Scenes {
		sm.Index = (sm.Index + 1) % len(sm.Scenes)
		if sm.Scenes[sm.Index].Name == name {
			break
		}
	}
}

func (sm *SceneManager) SetIndex(index int) {
	if index >= 0 && index < len(sm.Scenes) {
		sm.Index = index
	}
}
