/* =========================================================
   MAIN.JS
   Phase 5 Premium Interaction System
   ========================================================= */

"use strict";


document.addEventListener(
    "DOMContentLoaded",
    () => {


        /* =================================================
           ELEMENTS
           ================================================= */

        const loader =
            document.getElementById(
                "loader"
            );


        const navbar =
            document.getElementById(
                "navbar"
            );


        const hero =
            document.querySelector(
                ".hero"
            );


        const heroVisual =
            document.querySelector(
                ".hero__visual"
            );


        const crystal =
            document.querySelector(
                ".ice-crystal"
            );


        const navLinks =
            document.querySelectorAll(
                ".navbar__links a"
            );


        const sections =
            document.querySelectorAll(
                "main section[id]"
            );


        const reducedMotion =
            window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            );


        const finePointer =
            window.matchMedia(
                "(pointer: fine)"
            );


        /* =================================================
           WEBSITE READY
           ================================================= */

        function activateWebsite() {

            document.body.classList.add(
                "is-ready"
            );


            if (navbar) {

                navbar.classList.add(
                    "is-ready"
                );

            }


            document.dispatchEvent(
                new CustomEvent(
                    "site:ready"
                )
            );

        }


        /* =================================================
           LOADER
           ================================================= */

        window.setTimeout(
            () => {

                if (loader) {

                    loader.classList.add(
                        "is-hidden"
                    );

                }


                activateWebsite();


                window.setTimeout(
                    () => {

                        if (loader) {

                            loader.remove();

                        }

                    },
                    1000
                );

            },
            950
        );


        /* =================================================
           NAVBAR SCROLL STATE
           ================================================= */

        function updateNavbar() {

            if (!navbar) {

                return;

            }


            navbar.classList.toggle(
                "is-scrolled",
                window.scrollY > 35
            );

        }


        window.addEventListener(
            "scroll",
            updateNavbar,
            {
                passive: true
            }
        );


        updateNavbar();


        /* =================================================
           ACTIVE NAVIGATION
           ================================================= */

        if (
            sections.length &&
            navLinks.length
        ) {

            const sectionObserver =
                new IntersectionObserver(
                    (entries) => {

                        entries.forEach(
                            (entry) => {

                                if (
                                    !entry.isIntersecting
                                ) {

                                    return;

                                }


                                const id =
                                    entry.target.id;


                                navLinks.forEach(
                                    (link) => {

                                        const target =
                                            link
                                                .getAttribute(
                                                    "href"
                                                );


                                        link.classList.toggle(
                                            "is-active",
                                            target ===
                                            `#${id}`
                                        );

                                    }
                                );

                            }
                        );

                    },
                    {
                        threshold: .28,

                        rootMargin:
                            "-25% 0px -55% 0px"
                    }
                );


            sections.forEach(
                (section) => {

                    sectionObserver.observe(
                        section
                    );

                }
            );

        }


        /* =================================================
           HERO PARALLAX
           ================================================= */

        if (
            hero &&
            heroVisual &&
            finePointer.matches &&
            !reducedMotion.matches
        ) {

            let targetX = 0;
            let targetY = 0;

            let currentX = 0;
            let currentY = 0;


            let crystalTargetX = 0;
            let crystalTargetY = 0;

            let crystalX = 0;
            let crystalY = 0;


            hero.addEventListener(
                "pointermove",
                (event) => {

                    const rect =
                        hero
                            .getBoundingClientRect();


                    const x =
                        (
                            event.clientX -
                            rect.left
                        ) /
                        rect.width -
                        .5;


                    const y =
                        (
                            event.clientY -
                            rect.top
                        ) /
                        rect.height -
                        .5;


                    targetX =
                        x * 28;


                    targetY =
                        y * 20;


                    crystalTargetX =
                        x * 13;


                    crystalTargetY =
                        y * 10;

                },
                {
                    passive: true
                }
            );


            hero.addEventListener(
                "pointerleave",
                () => {

                    targetX = 0;
                    targetY = 0;

                    crystalTargetX = 0;
                    crystalTargetY = 0;

                }
            );


            function animateHero() {

                currentX +=
                    (
                        targetX -
                        currentX
                    ) *
                    .05;


                currentY +=
                    (
                        targetY -
                        currentY
                    ) *
                    .05;


                crystalX +=
                    (
                        crystalTargetX -
                        crystalX
                    ) *
                    .065;


                crystalY +=
                    (
                        crystalTargetY -
                        crystalY
                    ) *
                    .065;


                heroVisual.style.transform =
                    `
                    translate3d(
                        ${currentX}px,
                        ${currentY}px,
                        0
                    )
                    `;


                /*
                 * Jangan overwrite crystal animation.
                 * Custom properties digunakan untuk
                 * tambahan depth.
                 */

                if (crystal) {

                    crystal.style.setProperty(
                        "--mouse-x",
                        `${crystalX}px`
                    );


                    crystal.style.setProperty(
                        "--mouse-y",
                        `${crystalY}px`
                    );

                }


                requestAnimationFrame(
                    animateHero
                );

            }


            animateHero();

        }


        /* =================================================
           PROJECT POINTER LIGHT
           ================================================= */

        if (
            finePointer.matches &&
            !reducedMotion.matches
        ) {

            const projectImages =
                document.querySelectorAll(
                    ".project__image"
                );


            projectImages.forEach(
                (project) => {

                    project.addEventListener(
                        "pointermove",
                        (event) => {

                            const rect =
                                project
                                    .getBoundingClientRect();


                            const x =
                                event.clientX -
                                rect.left;


                            const y =
                                event.clientY -
                                rect.top;


                            project.style.setProperty(
                                "--pointer-x",
                                `${x}px`
                            );


                            project.style.setProperty(
                                "--pointer-y",
                                `${y}px`
                            );

                        }
                    );

                }
            );

        }


        /* =================================================
           SMOOTH INTERNAL ANCHORS
           ================================================= */

        const internalLinks =
            document.querySelectorAll(
                'a[href^="#"]'
            );


        internalLinks.forEach(
            (link) => {

                link.addEventListener(
                    "click",
                    (event) => {

                        const selector =
                            link.getAttribute(
                                "href"
                            );


                        if (
                            !selector ||
                            selector === "#"
                        ) {

                            return;

                        }


                        const target =
                            document.querySelector(
                                selector
                            );


                        if (!target) {

                            return;

                        }


                        event.preventDefault();


                        target.scrollIntoView(
                            {
                                behavior:
                                    reducedMotion.matches
                                        ? "auto"
                                        : "smooth",

                                block:
                                    "start"
                            }
                        );

                    }
                );

            }
        );


    }
);