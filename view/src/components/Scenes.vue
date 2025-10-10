<script
  setup
  lang="ts"
>

import SceneItem from "@/components/Sceneitem.vue";
import type { Scene, WsData } from "@/script.ts";

const props = defineProps<{
  data: WsData
}>();

</script>

<template>
  <div class="list">
    <SceneItem
      v-for="(scene, index) in data.scenes"
      :key="index"
      :scene="scene"
      :index="index"
      :isPlaying="index === data.index"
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
  overflow: auto;
  background: #111116;
}

</style>
