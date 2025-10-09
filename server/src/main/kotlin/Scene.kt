package com.github.kavos113.obsviewer

import kotlinx.serialization.Serializable
import kotlin.time.Duration

@Serializable
data class Scene(
    val name: String,
    val duration: Duration,
    val isShow: Boolean
)
