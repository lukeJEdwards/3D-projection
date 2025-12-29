#include <math.h>

#include "raylib.h"

#define FOREGROUND LIME
#define BACKGROUND DARKGRAY

const int WIDTH = 600;
const int HEIGHT = 600;

const Vector3 vs[] = {
    {0.25f, 0.25f, 0.25f},
    {-0.25f, 0.25f, 0.25f},
    {-0.25f, -0.25f, 0.25f},
    {0.25f, -0.25f, 0.25f},

    {0.25f, 0.25f, -0.25f},
    {-0.25f, 0.25f, -0.25f},
    {-0.25f, -0.25f, -0.25f},
    {0.25f, -0.25f, -0.25f},
};

const int fs[12][2] = {
    {0, 1},
    {1, 2},
    {2, 3},
    {3, 0},
    {4, 5},
    {5, 6},
    {6, 7},
    {7, 4},
    {0, 4},
    {1, 5},
    {2, 6},
    {3, 7}
};

void
point(Vector2 p)
{
    int s = 20;
    DrawRectangle(p.x - s / 2, p.y - s / 2, s, s, FOREGROUND);
}

void line(Vector2 p1, Vector2 p2){
    DrawLineEx(p1, p2, 3, FOREGROUND);
}

Vector2 toScreen(Vector2 p){
    Vector2 np = {
        (p.x + 1) / 2 * WIDTH,
        (1- (p.y + 1)/2) * HEIGHT
    };
    
    return np;
}

Vector2 project(Vector3 p){
    Vector2 np = {
        p.x/p.z,
        p.y/p.z
    };
    return np;
}

Vector3 translate(Vector3 p, double x, double y, double z){
    Vector3 np = {p.x + x, p.y + y, p.z + z};
    return np;
}

Vector3 rotateY(Vector3 p, double angle){
    double c = cos(angle);
    double s = sin(angle);
    Vector3 np = {
        p.x * c - p.z * s,
        p.y,
        p.x * s + p.z * c
    };
    return np;
}



int main()
{
    InitWindow(WIDTH, HEIGHT, "raylib basic window");
    SetTargetFPS(60);

    double angle = 0;


    while (!WindowShouldClose())
    {
        BeginDrawing();
        ClearBackground(BACKGROUND);

        angle += PI/4 * GetFrameTime();

        // for(int i = 0; i < 8; i++){
        //     point(toScreen(project(translate(rotateY(vs[i], angle), 0, 0, 1))));
        // }

        for(int i = 0; i < 12; i++){
            Vector3 p1 = vs[fs[i][0]];
            Vector3 p2 = vs[fs[i][1]];

            line(
                toScreen(project(translate(rotateY(p1, angle), 0, 0, 1))),
                toScreen(project(translate(rotateY(p2, angle), 0, 0, 1)))
            );
        }

        EndDrawing();
    }
    CloseWindow();
    return 0;
}