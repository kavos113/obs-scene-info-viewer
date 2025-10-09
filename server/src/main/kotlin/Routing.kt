package com.github.kavos113.obsviewer

import io.ktor.server.application.Application
import io.ktor.server.request.receive
import io.ktor.server.response.respondText
import io.ktor.server.routing.get
import io.ktor.server.routing.post
import io.ktor.server.routing.routing

fun Application.configureRouting() {
    routing {
        get("/") {
            call.respondText("Hello World!")
        }

        post("/scenes") {
            val scenes = call.receive<List<Scene>>()
            SceneManager.setScenes(scenes)
            call.respondText("Scene changed")
        }

        post("/scene/next") {
            val name = call.receive<String>()
            SceneManager.nextScene(name)
            call.respondText("Scene changed")
        }

        post("/scene/index") {
            val index = call.receive<Int>()
            SceneManager.setIndex(index)
            call.respondText("Scene changed")
        }
    }
}
