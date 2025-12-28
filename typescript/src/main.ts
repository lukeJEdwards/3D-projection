import type { point2D, point3D } from "./types.d.ts"

const BACKGROUND = "#101010"
const FORGROUND = "#50FF50"

const WIDTH = 600
const HEIGHT = 600
const FPS = 60

const viewport: HTMLCanvasElement = document.getElementById("viewport") as HTMLCanvasElement
const ctx: CanvasRenderingContext2D = viewport.getContext("2d") as CanvasRenderingContext2D
viewport.width = WIDTH
viewport.height = HEIGHT


function clear(): void {
  ctx.fillStyle = BACKGROUND
  ctx.fillRect(0, 0, WIDTH, HEIGHT)
}

function point({ x, y }: point2D): void {
  const s = 20
  ctx.fillStyle = FORGROUND
  ctx.fillRect(x - s / 2, y - s / 2, s, s)
}

function line(p1:point2D, p2:point2D){
  ctx.beginPath()
  ctx.moveTo(p1.x, p1.y)
  ctx.lineTo(p2.x, p2.y)
  ctx.lineWidth = 3
  ctx.strokeStyle = FORGROUND
  ctx.stroke()
}

function to_screenview(p: point2D): point2D {
  return {
    x: (p.x + 1) / 2 * WIDTH,
    y: (1 - (p.y + 1) / 2) * HEIGHT
  }
}

function project({ x, y, z, }: point3D): point2D {
  return {
    x: x / z,
    y: y / z
  }
}

function translateZ({x, y, z}: point3D, dz:number): point3D{
  return {x, y, z: z + dz}
}

function rotateXZ({x, y, z}:point3D, angle: number): point3D{
  const c = Math.cos(angle)
  const s = Math.sin(angle)
  
  return {
    x: x*c-z*s,
    y,
    z: x*s+z*c 
  }
}

const vs: point3D[] = [
  { x: 0.25, y: 0.25, z: 0.25 },
  { x: -0.25, y: 0.25, z: 0.25 },
  { x: -0.25, y: -0.25, z: 0.25 },
  { x: 0.25, y: -0.25, z: 0.25 },

  { x: 0.25, y: 0.25, z: -0.25 },
  { x: -0.25, y: 0.25, z: -0.25 },
  { x: -0.25, y: -0.25, z: -0.25 },
  { x: 0.25, y: -0.25, z: -0.25 },
]

const fs = [
  [0, 1, 2, 3],
  [4, 5, 6, 7],
  [0, 4],
  [1, 5],
  [2, 6],
  [3, 7]
]

let angle = 0

function frame() {
  clear()
  const dt = 1/FPS
  angle += Math.PI /4  * dt


  for(const f of fs){
    for(let i = 0; i < f.length; i++){
      const p1 = vs[f[i]]
      const p2 = vs[f[(i + 1)%f.length]]
      line(
        to_screenview(project(translateZ(rotateXZ(p1, angle), 1))), 
        to_screenview(project(translateZ(rotateXZ(p2, angle), 1)))
      )
    }
  }
  setTimeout(frame, 1000 / FPS)
}

setTimeout(frame, 1000 / FPS)
frame()