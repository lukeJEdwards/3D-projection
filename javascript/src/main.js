import {rotate, translate} from "./vector_functions.js"

import settings from "./settings.js"

import cube from "./obj/cube.js"


const viewport = document.getElementById("viewport")
const ctx = viewport.getContext("2d")
viewport.width = settings.display.width
viewport.height = settings.display.height


function clear() {
    ctx.fillStyle = settings.colours.background
    ctx.fillRect(0, 0, settings.display.width, settings.display.height)
}

function point({ x, y }) {
    const s = 20
    ctx.fillStyle = settings.colours.foreground
    ctx.fillRect(x - s / 2, y - s / 2, s, s)
}

function line(p1, p2) {
    ctx.beginPath()
    ctx.moveTo(p1.x, p1.y)
    ctx.lineTo(p2.x, p2.y)
    ctx.lineWidth = 3
    ctx.strokeStyle = settings.colours.foreground
    ctx.stroke()
}

function to_screenview(p) {
    return {
        x: (p.x + 1) / 2 * settings.display.width,
        y: (1 - (p.y + 1) / 2) * settings.display.height
    }
}

function project({ x, y, z, }) {
    return {
        x: x / z,
        y: y / z
    }
}

let angle = 0

let vs = cube.vs
let fs = cube.fs

function frame() {
    clear()
    const dt = 1 / settings.FPS
    angle += Math.PI / 4 * dt

    let a = [0, angle, 0]
    let t = [0, 0, 2]


    for (const f of fs) {
        for (let i = 0; i < f.length; i++) {
            const p1 = vs[f[i]]
            const p2 = vs[f[(i + 1) % f.length]]
            line(
                to_screenview(project(translate(rotate(p1, ...a), ...t))),
                to_screenview(project(translate(rotate(p2, ...a), ...t)))
            )
        }
    }
    setTimeout(frame, 1000 / settings.FPS)
}

setTimeout(frame, 1000 / settings.FPS)