/**
===================
vector 3 functions
===================

**/
export function rotateX({ x, y, z }, angle) {
    const c = Math.cos(angle)
    const s = Math.sin(angle)

    return {
        x,
        y: y * c - z * s,
        z: y * s + z * c,
    }
}

export function rotateY({ x, y, z }, angle) {
    const c = Math.cos(angle)
    const s = Math.sin(angle)

    return {
        x: x * c - z * s,
        y,
        z: x * s + z * c
    }
}

export function rotateZ({ x, y, z }, angle) {
    const c = Math.cos(angle)
    const s = Math.sin(angle)

    return {
        x: x * c - y * s,
        y: x * s + y * c,
        z
    }
}


export function rotate(p1, ax = 0, ay = 0, az = 0) {
    // euler roation will have gimble lock
    // TODO: implement quaternion roation
    let np = { ...p1 }
    np = rotateX(np, ax);
    np = rotateY(np, ay);
    np = rotateZ(np, az);

    return np;
}


export function translate({ x, y, z }, dx, dy, dz) {
    return { x: x + dx, y: y + dy, z: z + dz }
}
