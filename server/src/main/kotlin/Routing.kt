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
import io.ktor.server.application.log
import io.ktor.server.request.receiveText
import io.ktor.server.response.respond
import io.ktor.server.routing.application
import io.ktor.util.logging.error
import java.util.Locale
import kotlinx.serialization.Serializable
import kotlin.time.Duration.Companion.seconds

@Serializable
private data class SceneRequest(
    val name: String,
    val duration: Int,
    val isShow: Boolean
)

fun Application.configureRouting() {
    routing {
        staticResources("/static", "static")

        get("/") {
            val scenes = SceneManager.scenes
            val playingIndex = SceneManager.currentSceneIndex
            val nextIndex = if (scenes.isEmpty()) -1 else (playingIndex + 1) % scenes.size
            val vmScenes = scenes.map { scene ->
                val totalSec = scene.duration.inWholeSeconds
                val mm = totalSec / 60
                val ss = totalSec % 60
                mapOf(
                    "name" to scene.name,
                    "durationText" to String.format("%d:%02d", mm, ss),
                    "isShow" to scene.isShow
                )
            }
            val model = mapOf(
                "scenes" to vmScenes,
                "currentIndex" to nextIndex
            )
            call.respond(ThymeleafContent("index", model, null, ContentType.Text.Html, Locale.JAPANESE))
        }

        post("/scenes") {
            try {
                val payload = call.receive<List<SceneRequest>>()
                val scenes = payload.map { Scene(it.name, it.duration.seconds, it.isShow) }
                SceneManager.setScenes(scenes)
                call.respond(HttpStatusCode.Created)
            } catch (e: Exception) {
                application.log.error(e)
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
