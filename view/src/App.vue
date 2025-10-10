<script setup lang="ts">
import Scenes from "@/components/Scenes.vue";
import type { Scene, WsData } from "@/script.ts";
import { ref } from "vue";

const sceneData = ref<WsData>({
  scenes: [],
  index: 0
});

const sampleData = {
  scenes: [
    { name: "Scene 1", duration: 120, isShow: true },
    { name: "Scene 2", duration: 90, isShow: true },
    { name: "Scene 3", duration: 150, isShow: false },
    { name: "Scene 4", duration: 60, isShow: true },
  ],
  index: 1
}

const ws = new WebSocket("ws://localhost:8080/ws");
ws.addEventListener("message", (event) => {
  const data = JSON.parse(event.data);
  console.log(data);
  sceneData.value = data;
  console.log("Updated sceneData:", sceneData.value);
})
</script>

<template>
  <Scenes :data="sceneData"/>
</template>

<style scoped>
</style>
