/* =========================================================
   PARTICLES.JS
   Premium Ice Blue Particle Constellation
   ========================================================= */

"use strict";


/* =========================================================
   CANVAS SETUP
   ========================================================= */

const canvas = document.getElementById("particleCanvas");

if (canvas) {

    const ctx = canvas.getContext("2d");

    let width = 0;
    let height = 0;

    let pixelRatio = 1;

    let particles = [];

    let animationFrame = null;

    let isPageVisible = true;


    /* =====================================================
       CONFIGURATION
       ===================================================== */

    const config = {

        desktopDensity: 120,

        tabletDensity: 75,

        mobileDensity: 45,

        minRadius: 0.6,

        maxRadius: 2.1,

        minSpeed: 0.08,

        maxSpeed: 0.32,

        connectionDistance: 165,

        mouseConnectionDistance: 180,

        mouseForceRadius: 150,

        mouseForce: 0.018,

        maxLineOpacity: 0.16,

        glowStrength: 12

    };


    /* =====================================================
       REDUCED MOTION
       ===================================================== */

    const reduceMotion =
        window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        );


    /* =====================================================
       POINTER
       ===================================================== */

    const pointer = {

        x: null,

        y: null,

        active: false

    };


    window.addEventListener(
        "pointermove",
        (event) => {

            pointer.x = event.clientX;

            pointer.y = event.clientY;

            pointer.active = true;

        },
        {
            passive: true
        }
    );


    window.addEventListener(
        "pointerleave",
        () => {

            pointer.active = false;

        }
    );


    window.addEventListener(
        "blur",
        () => {

            pointer.active = false;

        }
    );


    /* =====================================================
       HELPERS
       ===================================================== */

    function random(min, max) {

        return (
            Math.random() *
            (max - min)
        ) + min;

    }


    function clamp(value, min, max) {

        return Math.max(
            min,
            Math.min(
                max,
                value
            )
        );

    }


    function getParticleCount() {

        const screenWidth =
            window.innerWidth;


        if (screenWidth <= 600) {

            return config.mobileDensity;

        }


        if (screenWidth <= 1000) {

            return config.tabletDensity;

        }


        /*
         * Sedikit adaptif untuk monitor besar.
         */

        const extra =
            Math.floor(
                (
                    screenWidth - 1200
                ) / 100
            );


        return clamp(
            config.desktopDensity + extra,
            95,
            145
        );

    }


    /* =====================================================
       PARTICLE CLASS
       ===================================================== */

    class Particle {

        constructor() {

            this.reset(true);

        }


        reset(initial = false) {

            this.x =
                random(
                    0,
                    width
                );


            this.y =
                random(
                    0,
                    height
                );


            this.radius =
                random(
                    config.minRadius,
                    config.maxRadius
                );


            this.baseRadius =
                this.radius;


            this.velocityX =
                random(
                    -config.maxSpeed,
                    config.maxSpeed
                );


            this.velocityY =
                random(
                    -config.maxSpeed,
                    config.maxSpeed
                );


            /*
             * Jangan terlalu banyak partikel
             * bergerak cepat.
             */

            this.velocityX *=
                random(
                    config.minSpeed,
                    1
                );


            this.velocityY *=
                random(
                    config.minSpeed,
                    1
                );


            /*
             * Depth memberi variasi ukuran,
             * opacity dan kecepatan.
             */

            this.depth =
                random(
                    0.35,
                    1
                );


            this.alpha =
                random(
                    0.18,
                    0.75
                ) *
                this.depth;


            this.twinkleSpeed =
                random(
                    0.005,
                    0.018
                );


            this.twinklePhase =
                random(
                    0,
                    Math.PI * 2
                );


            this.twinkleDirection =
                Math.random() >
                0.5
                    ? 1
                    : -1;


            /*
             * Sedikit variasi ice blue.
             */

            const colorChance =
                Math.random();


            if (colorChance > 0.82) {

                this.color =
                    "194, 241, 255";

            } else if (
                colorChance > 0.45
            ) {

                this.color =
                    "145, 228, 255";

            } else {

                this.color =
                    "93, 213, 255";

            }


            /*
             * Hindari pop yang mencolok
             * saat resize.
             */

            if (!initial) {

                this.alpha *= 0.8;

            }

        }


        update() {

            /*
             * Floating movement
             */

            this.x +=
                this.velocityX *
                this.depth;


            this.y +=
                this.velocityY *
                this.depth;


            /*
             * Soft mouse interaction
             */

            if (
                pointer.active &&
                pointer.x !== null &&
                pointer.y !== null
            ) {

                const dx =
                    this.x -
                    pointer.x;


                const dy =
                    this.y -
                    pointer.y;


                const distanceSquared =
                    dx * dx +
                    dy * dy;


                const forceRadiusSquared =
                    config.mouseForceRadius *
                    config.mouseForceRadius;


                if (
                    distanceSquared <
                    forceRadiusSquared &&
                    distanceSquared >
                    0
                ) {

                    const distance =
                        Math.sqrt(
                            distanceSquared
                        );


                    const force =
                        (
                            1 -
                            distance /
                            config.mouseForceRadius
                        ) *
                        config.mouseForce;


                    this.x +=
                        (
                            dx /
                            distance
                        ) *
                        force *
                        45;


                    this.y +=
                        (
                            dy /
                            distance
                        ) *
                        force *
                        45;

                }

            }


            /*
             * Seamless looping.
             */

            const margin = 30;


            if (
                this.x <
                -margin
            ) {

                this.x =
                    width + margin;

            }


            if (
                this.x >
                width + margin
            ) {

                this.x =
                    -margin;

            }


            if (
                this.y <
                -margin
            ) {

                this.y =
                    height + margin;

            }


            if (
                this.y >
                height + margin
            ) {

                this.y =
                    -margin;

            }


            /*
             * Ice twinkle.
             */

            this.twinklePhase +=
                this.twinkleSpeed *
                this.twinkleDirection;


            const twinkle =
                Math.sin(
                    this.twinklePhase
                );


            this.currentAlpha =
                clamp(
                    this.alpha +
                    twinkle * 0.12,
                    0.08,
                    0.9
                );


            this.radius =
                this.baseRadius +
                twinkle * 0.12;

        }


        draw() {

            ctx.beginPath();


            ctx.arc(
                this.x,
                this.y,
                Math.max(
                    0.3,
                    this.radius
                ),
                0,
                Math.PI * 2
            );


            ctx.fillStyle =
                `rgba(
                    ${this.color},
                    ${this.currentAlpha}
                )`;


            /*
             * Glow hanya diberikan pada
             * sebagian partikel.
             */

            if (
                this.radius >
                1.35
            ) {

                ctx.shadowBlur =
                    config.glowStrength *
                    this.depth;


                ctx.shadowColor =
                    `rgba(
                        ${this.color},
                        0.6
                    )`;

            } else {

                ctx.shadowBlur = 0;

            }


            ctx.fill();


            ctx.shadowBlur = 0;

        }

    }


    /* =====================================================
       INITIALIZE PARTICLES
       ===================================================== */

    function createParticles() {

        const count =
            getParticleCount();


        particles = [];


        for (
            let index = 0;
            index < count;
            index++
        ) {

            particles.push(
                new Particle()
            );

        }

    }


    /* =====================================================
       CANVAS RESIZE
       ===================================================== */

    function resizeCanvas() {

        width =
            window.innerWidth;


        height =
            window.innerHeight;


        /*
         * Batasi DPR untuk performa.
         */

        pixelRatio =
            Math.min(
                window.devicePixelRatio || 1,
                2
            );


        canvas.width =
            Math.floor(
                width *
                pixelRatio
            );


        canvas.height =
            Math.floor(
                height *
                pixelRatio
            );


        canvas.style.width =
            `${width}px`;


        canvas.style.height =
            `${height}px`;


        ctx.setTransform(
            pixelRatio,
            0,
            0,
            pixelRatio,
            0,
            0
        );


        createParticles();

    }


    /* =====================================================
       CONNECTION LINES
       ===================================================== */

    function drawConnections() {

        const length =
            particles.length;


        for (
            let i = 0;
            i < length;
            i++
        ) {

            const particleA =
                particles[i];


            for (
                let j = i + 1;
                j < length;
                j++
            ) {

                const particleB =
                    particles[j];


                const dx =
                    particleA.x -
                    particleB.x;


                const dy =
                    particleA.y -
                    particleB.y;


                const distanceSquared =
                    dx * dx +
                    dy * dy;


                const maxDistance =
                    config.connectionDistance;


                if (
                    distanceSquared >
                    maxDistance *
                    maxDistance
                ) {

                    continue;

                }


                const distance =
                    Math.sqrt(
                        distanceSquared
                    );


                let opacity =
                    (
                        1 -
                        distance /
                        maxDistance
                    ) *
                    config.maxLineOpacity;


                /*
                 * Partikel background memiliki
                 * koneksi lebih lembut.
                 */

                opacity *=
                    (
                        particleA.depth +
                        particleB.depth
                    ) / 2;


                if (
                    opacity <= 0.01
                ) {

                    continue;

                }


                ctx.beginPath();


                ctx.moveTo(
                    particleA.x,
                    particleA.y
                );


                ctx.lineTo(
                    particleB.x,
                    particleB.y
                );


                ctx.strokeStyle =
                    `rgba(
                        126,
                        220,
                        255,
                        ${opacity}
                    )`;


                ctx.lineWidth =
                    0.55;


                ctx.stroke();

            }

        }

    }


    /* =====================================================
       POINTER CONNECTIONS
       ===================================================== */

    function drawPointerConnections() {

        if (
            !pointer.active ||
            pointer.x === null ||
            pointer.y === null
        ) {

            return;

        }


        particles.forEach(
            (particle) => {

                const dx =
                    particle.x -
                    pointer.x;


                const dy =
                    particle.y -
                    pointer.y;


                const distanceSquared =
                    dx * dx +
                    dy * dy;


                const maxDistance =
                    config.mouseConnectionDistance;


                if (
                    distanceSquared >
                    maxDistance *
                    maxDistance
                ) {

                    return;

                }


                const distance =
                    Math.sqrt(
                        distanceSquared
                    );


                const opacity =
                    (
                        1 -
                        distance /
                        maxDistance
                    ) *
                    0.22;


                ctx.beginPath();


                ctx.moveTo(
                    pointer.x,
                    pointer.y
                );


                ctx.lineTo(
                    particle.x,
                    particle.y
                );


                const gradient =
                    ctx.createLinearGradient(
                        pointer.x,
                        pointer.y,
                        particle.x,
                        particle.y
                    );


                gradient.addColorStop(
                    0,
                    `rgba(
                        194,
                        241,
                        255,
                        ${opacity}
                    )`
                );


                gradient.addColorStop(
                    1,
                    "rgba(93, 213, 255, 0)"
                );


                ctx.strokeStyle =
                    gradient;


                ctx.lineWidth =
                    0.7;


                ctx.stroke();

            }
        );

    }


    /* =====================================================
       POINTER GLOW
       ===================================================== */

    function drawPointerGlow() {

        if (
            !pointer.active ||
            pointer.x === null ||
            pointer.y === null
        ) {

            return;

        }


        const gradient =
            ctx.createRadialGradient(
                pointer.x,
                pointer.y,
                0,
                pointer.x,
                pointer.y,
                120
            );


        gradient.addColorStop(
            0,
            "rgba(145, 228, 255, 0.055)"
        );


        gradient.addColorStop(
            0.4,
            "rgba(93, 213, 255, 0.025)"
        );


        gradient.addColorStop(
            1,
            "rgba(93, 213, 255, 0)"
        );


        ctx.fillStyle =
            gradient;


        ctx.beginPath();


        ctx.arc(
            pointer.x,
            pointer.y,
            120,
            0,
            Math.PI * 2
        );


        ctx.fill();

    }


    /* =====================================================
       RENDER
       ===================================================== */

    function render() {

        if (!isPageVisible) {

            return;

        }


        ctx.clearRect(
            0,
            0,
            width,
            height
        );


        drawPointerGlow();


        /*
         * Garis dirender sebelum dots supaya
         * partikel tetap terlihat tajam.
         */

        drawConnections();


        drawPointerConnections();


        particles.forEach(
            (particle) => {

                if (
                    !reduceMotion.matches
                ) {

                    particle.update();

                }


                particle.draw();

            }
        );


        animationFrame =
            requestAnimationFrame(
                render
            );

    }


    /* =====================================================
       VISIBILITY PERFORMANCE
       ===================================================== */

    document.addEventListener(
        "visibilitychange",
        () => {

            isPageVisible =
                !document.hidden;


            if (
                isPageVisible &&
                !animationFrame
            ) {

                render();

            }


            if (
                !isPageVisible &&
                animationFrame
            ) {

                cancelAnimationFrame(
                    animationFrame
                );


                animationFrame =
                    null;

            }

        }
    );


    /* =====================================================
       RESIZE
       ===================================================== */

    let resizeTimer = null;


    window.addEventListener(
        "resize",
        () => {

            clearTimeout(
                resizeTimer
            );


            resizeTimer =
                setTimeout(
                    resizeCanvas,
                    160
                );

        },
        {
            passive: true
        }
    );


    /* =====================================================
       REDUCED MOTION CHANGE
       ===================================================== */

    reduceMotion.addEventListener(
        "change",
        () => {

            createParticles();

        }
    );


    /* =====================================================
       START
       ===================================================== */

    resizeCanvas();

    render();

}