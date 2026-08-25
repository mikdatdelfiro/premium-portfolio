/* =========================================================
   MAGNETIC.JS
   Magnetic button interaction
   ========================================================= */

"use strict";


const magneticElements =
    document.querySelectorAll(
        ".magnetic"
    );


const magneticPointer =
    window.matchMedia(
        "(pointer: fine)"
    );


const magneticReducedMotion =
    window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );


if (
    magneticPointer.matches &&
    !magneticReducedMotion.matches
) {

    magneticElements.forEach(
        (element) => {

            let frame = null;


            element.addEventListener(
                "pointermove",
                (event) => {

                    const rect =
                        element.getBoundingClientRect();


                    const centerX =
                        rect.left +
                        rect.width / 2;


                    const centerY =
                        rect.top +
                        rect.height / 2;


                    const differenceX =
                        event.clientX -
                        centerX;


                    const differenceY =
                        event.clientY -
                        centerY;


                    const strength =
                        Number(
                            element.dataset
                                .magneticStrength
                        ) || .24;


                    const moveX =
                        differenceX *
                        strength;


                    const moveY =
                        differenceY *
                        strength;


                    cancelAnimationFrame(
                        frame
                    );


                    frame =
                        requestAnimationFrame(
                            () => {

                                element.style.transform =
                                    `
                                    translate3d(
                                        ${moveX}px,
                                        ${moveY}px,
                                        0
                                    )
                                    `;

                            }
                        );

                }
            );


            element.addEventListener(
                "pointerleave",
                () => {

                    cancelAnimationFrame(
                        frame
                    );


                    element.style.transform =
                        `
                        translate3d(
                            0,
                            0,
                            0
                        )
                        `;

                }
            );

        }
    );

}