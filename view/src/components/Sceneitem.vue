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
}

/* サイネージ：6行をちょうど表示 */
.row {
  display: grid;
  grid-template-columns: 10vw 1fr 18vw; /* 番号 / タイトル / 長さ */
  gap: 1.5vw;
  height: calc(100vh / 6);
  padding: 0 2vw;
  align-items: center;
  border-top: 1px solid #1e1e26;
  font-size: clamp(28px, 4.2vh, 64px);
}

.row:first-child {
  border-top: none;
}

.name {
  font-weight: 800;
  letter-spacing: 0.02em;
}

.dur, .idx {
  font-variant-numeric: tabular-nums;
  opacity: 0.95;
}

.idx, .dur { text-align: right; }

.current {
  background: linear-gradient(90deg, rgba(0, 200, 120, 0.22), transparent 70%);
  position: relative;
}

.badge {
  display: inline-block;
  padding: 0.25em 0.7em;
  border-radius: 999px;
  font-size: 0.55em; /* 親フォントに追従して相対的に表示 */
  margin-right: 0.6em;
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
