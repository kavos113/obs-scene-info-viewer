export interface Scene {
  name: string;
  duration: number;
  is_show: boolean;
}

export interface WsData {
  scenes: Scene[];
  index: number;
}

export const toDurationText = (duration: number) => {
  const minutes = Math.floor(duration / 60);
  const seconds = duration % 60;
  // 00:00 format
  return `${minutes.toString().padStart(2, '0')}:${seconds
    .toString()
    .padStart(2, '0')}`;
}
