<script
  setup
  lang="ts"
>

import SceneItem from "@/components/Sceneitem.vue";
import type { WsData } from "@/script.ts";
import { computed } from "vue";

const props = defineProps<{
  data: WsData
}>();

// data.index を先頭に回す + isShow=false を除外したリスト
const playlistScenes = computed(() => {
  const scenes = props.data?.scenes ?? [];
  const n = scenes.length;
  if (n === 0) return [] as typeof scenes;
  const start = Math.min(Math.max(props.data.index ?? 0, 0), n - 1);
  const rotated = scenes.slice(start).concat(scenes.slice(0, start));
  return rotated.filter(s => s.is_show);
});

const currentScene = computed(() => {
  const index = props.data?.index ?? 0;
  const current = props.data?.scenes?.[index] ?? null;
  const numScenes = props.data?.scenes?.length ?? 1;
  if (current?.is_show) return current;

  for (let i = 0; i < numScenes; i++) {
    const idx = ((index ?? 0) + i) % numScenes;
    const scene = props.data?.scenes?.[idx];
    if (scene?.is_show) return scene;
  }

  return props.data?.scenes?.[props.data?.index] ?? null
});
</script>

<template>
  <div class="list">
    <SceneItem
      v-for="(scene, index) in playlistScenes"
      :key="index"
      :scene="scene"
      :index="index"
      :isPlaying="scene === currentScene"
    />
  </div>
</template>

<style scoped>
:root {
  color-scheme: light dark;
}

body {
  font-family: system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji";
  margin: 0;
  background: #0b0b0c;
  color: #e7e7ea;
  font-size: 20px;
}

main {
  padding: 0;
  height: 100vh;
}

.list {
  width: 100vw;
  height: 100vh;
  margin: 0;
  border: none;
  border-radius: 0;
  overflow: hidden;
  background: #111116;
}

</style>
