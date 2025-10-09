package com.github.kavos113.obsviewer

object SceneManager {
    val scenes = mutableListOf<Scene>()
    var currentSceneIndex = 0

    fun getCurrentScene(): Scene = scenes[currentSceneIndex]

    fun setScenes(newScenes: List<Scene>) {
        scenes.clear()
        scenes.addAll(newScenes)
        currentSceneIndex = 0
    }

    fun setIndex(index: Int) {
        if (index in scenes.indices) {
            currentSceneIndex = index
        }
    }

    fun nextScene(name: String) {
        while (true) {
            currentSceneIndex = (currentSceneIndex + 1) % scenes.size
            if (scenes[currentSceneIndex].name == name) {
                break
            }
        }
    }
}