<script
  setup
  lang="ts"
>
import { type Scene, toDurationText } from "@/script.ts";

const props = defineProps<{
  scene: Scene
  index: number
  isPlaying: boolean
}>();
</script>

<template>
  <div class="row" :class="{ current: props.isPlaying }">
    <div class="idx">{{ props.index + 1 }}</div>
    <div class="name">
      <span class="badge next" v-if="props.isPlaying">▶ Next</span>
      <span>{{ props.scene.name }}</span>
    </div>
    <div class="dur">{{ toDurationText(props.scene.duration) }}</div>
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

.row {
  display: grid;
  grid-template-columns: 80px 1fr 160px 120px;
  gap: 16px;
  padding: 18px 22px;
  align-items: center;
  border-top: 1px solid #1e1e26;
  font-size: 22px;
}

.row:first-child {
  border-top: none;
}

.name {
  font-weight: 700;
}

.dur, .vis, .idx {
  font-variant-numeric: tabular-nums;
  opacity: 0.9;
}

.idx {
  text-align: right;
  opacity: 0.7;
}

.current {
  background: linear-gradient(90deg, rgba(0, 200, 120, 0.18), transparent 70%);
  position: relative;
}

.badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 14px;
  margin-right: 10px;
}

.badge.next {
  background: #153d2a;
  color: #7CFFA7;
  border: 1px solid #1f5c3d;
}

.badge.playing {
  background: #2a153d;
  color: #c6a7ff;
  border: 1px solid #3d1f5c;
}
</style>
