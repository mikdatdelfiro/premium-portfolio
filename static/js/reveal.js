/* =========================================================
   REVEAL.JS
   Premium scroll reveal + hero stagger
   ========================================================= */

"use strict";


const revealItems =
    document.querySelectorAll(
        ".reveal"
    );


const reducedMotion =
    window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );


/* =========================================================
   REDUCED MOTION
   ========================================================= */

if (reducedMotion.matches) {

    revealItems.forEach(
        (element) => {

            element.classList.add(
                "is-visible"
            );

        }
    );

}


/* =========================================================
   NORMAL MOTION
   ========================================================= */

else {

    const heroRevealItems =
        document.querySelectorAll(
            ".hero .reveal"
        );


    const scrollRevealItems =
        Array.from(
            revealItems
        ).filter(
            (element) => {

                return !element.closest(
                    ".hero"
                );

            }
        );


    /* =====================================================
       HERO STAGGER
       ===================================================== */

    heroRevealItems.forEach(
        (element, index) => {

            element.style.transitionDelay =
                `${120 + index * 130}ms`;

        }
    );


    function revealHero() {

        heroRevealItems.forEach(
            (element) => {

                element.classList.add(
                    "is-visible"
                );

            }
        );

    }


    /*
     * Main.js akan mengirim event ini
     * setelah loader mulai menghilang.
     */

    document.addEventListener(
        "site:ready",
        revealHero,
        {
            once: true
        }
    );


    /*
     * Fallback jika loader/event bermasalah.
     */

    window.setTimeout(
        revealHero,
        3000
    );


    /* =====================================================
       SCROLL STAGGER
       ===================================================== */

    const sections =
        document.querySelectorAll(
            "section"
        );


    sections.forEach(
        (section) => {

            const children =
                section.querySelectorAll(
                    ".reveal"
                );


            children.forEach(
                (element, index) => {

                    if (
                        element.closest(
                            ".hero"
                        )
                    ) {

                        return;

                    }


                    element.style.transitionDelay =
                        `${Math.min(
                            index * 90,
                            270
                        )}ms`;

                }
            );

        }
    );


    /* =====================================================
       INTERSECTION OBSERVER
       ===================================================== */

    if (
        "IntersectionObserver"
        in window
    ) {

        const observer =
            new IntersectionObserver(
                (entries) => {

                    entries.forEach(
                        (entry) => {

                            if (
                                !entry.isIntersecting
                            ) {

                                return;

                            }


                            entry.target.classList.add(
                                "is-visible"
                            );


                            observer.unobserve(
                                entry.target
                            );

                        }
                    );

                },
                {
                    threshold: 0.12,

                    rootMargin:
                        "0px 0px -10% 0px"
                }
            );


        scrollRevealItems.forEach(
            (element) => {

                observer.observe(
                    element
                );

            }
        );

    }


    /* =====================================================
       FALLBACK
       ===================================================== */

    else {

        scrollRevealItems.forEach(
            (element) => {

                element.classList.add(
                    "is-visible"
                );

            }
        );

    }

}