package com.github.kavos113.obsviewer

import io.ktor.server.application.Application
import io.ktor.server.request.receive
import io.ktor.server.response.respondText
import io.ktor.server.routing.get
import io.ktor.server.routing.post
import io.ktor.server.routing.routing
import io.ktor.server.thymeleaf.ThymeleafContent
import io.ktor.server.http.content.staticResources
import io.ktor.http.ContentType
import io.ktor.http.HttpStatusCode
import io.ktor.server.response.respond
import java.util.Locale

fun Application.configureRouting() {
    routing {
        // Serve static files (CSS, images, etc.) from resources/static
        staticResources("/static", "static")

        get("/") {
            val scenes = SceneManager.scenes
            val currentIndex = SceneManager.currentSceneIndex
            val model = mapOf(
                "scenes" to scenes,
                "currentIndex" to currentIndex
            )
            call.respond(ThymeleafContent("index", model, null, ContentType.Text.Html, Locale.JAPANESE))
        }

        post("/scenes") {
            try {
                val scenes = call.receive<List<Scene>>()
                SceneManager.setScenes(scenes)
                call.respond(HttpStatusCode.Created)
            } catch (e: Exception) {
                e.printStackTrace()
                call.respond(HttpStatusCode.BadRequest, "Invalid scene data")
            }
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
