<script setup lang="ts">
import Scenes from "@/components/Scenes.vue";
import type { Scene, WsData } from "@/script.ts";
import { ref } from "vue";

const sceneData = ref<WsData>({
  scenes: [],
  index: 0
});

const ws = new WebSocket("ws://localhost:8080");
ws.addEventListener("message", (event) => {
  const data = JSON.parse(event.data);
  console.log(data);
  sceneData.value = data;
})
</script>

<template>
  <Scenes :scenes="sceneData"/>
</template>

<style scoped>
</style>
