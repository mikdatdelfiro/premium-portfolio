/* =========================================================
   CURSOR.JS
   Premium Ice Blue Custom Cursor
   ========================================================= */

"use strict";


const cursor =
    document.getElementById(
        "customCursor"
    );


const finePointer =
    window.matchMedia(
        "(pointer: fine)"
    );


const reducedCursorMotion =
    window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );


if (
    cursor &&
    finePointer.matches &&
    !reducedCursorMotion.matches
) {

    let targetX =
        window.innerWidth / 2;


    let targetY =
        window.innerHeight / 2;


    let currentX =
        targetX;


    let currentY =
        targetY;


    let cursorVisible =
        false;


    /* =====================================================
       POINTER POSITION
       ===================================================== */

    window.addEventListener(
        "pointermove",
        (event) => {

            targetX =
                event.clientX;


            targetY =
                event.clientY;


            if (
                !cursorVisible
            ) {

                cursorVisible =
                    true;


                cursor.classList.add(
                    "is-active"
                );

            }

        },
        {
            passive: true
        }
    );


    /* =====================================================
       SMOOTH FOLLOW
       ===================================================== */

    function renderCursor() {

        currentX +=
            (
                targetX -
                currentX
            ) * .18;


        currentY +=
            (
                targetY -
                currentY
            ) * .18;


        cursor.style.transform =
            `
            translate3d(
                ${currentX}px,
                ${currentY}px,
                0
            )
            translate(
                -50%,
                -50%
            )
            `;


        requestAnimationFrame(
            renderCursor
        );

    }


    renderCursor();


    /* =====================================================
       INTERACTIVE ELEMENTS
       ===================================================== */

    const interactiveElements =
        document.querySelectorAll(
            `
            a,
            button,
            .magnetic,
            .service-card,
            .project
            `
        );


    interactiveElements.forEach(
        (element) => {

            element.addEventListener(
                "pointerenter",
                () => {

                    cursor.classList.add(
                        "is-hovering"
                    );

                }
            );


            element.addEventListener(
                "pointerleave",
                () => {

                    cursor.classList.remove(
                        "is-hovering"
                    );

                }
            );

        }
    );


    /* =====================================================
       CLICK FEEDBACK
       ===================================================== */

    window.addEventListener(
        "pointerdown",
        () => {

            cursor.classList.add(
                "is-pressed"
            );

        }
    );


    window.addEventListener(
        "pointerup",
        () => {

            cursor.classList.remove(
                "is-pressed"
            );

        }
    );


    /* =====================================================
       WINDOW LEAVE
       ===================================================== */

    document.addEventListener(
        "mouseleave",
        () => {

            cursor.classList.remove(
                "is-active"
            );

        }
    );


    document.addEventListener(
        "mouseenter",
        () => {

            if (
                cursorVisible
            ) {

                cursor.classList.add(
                    "is-active"
                );

            }

        }
    );

}