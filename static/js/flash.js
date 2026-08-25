/* =========================================================
   FLASH.JS
   Premium notification lifecycle
   ========================================================= */

"use strict";


document.addEventListener(
    "DOMContentLoaded",
    () => {

        const flashMessages =
            document.querySelectorAll(
                "[data-flash]"
            );


        if (!flashMessages.length) {
            return;
        }


        /* =================================================
           REMOVE FLASH
           ================================================= */

        function removeFlash(
            flash
        ) {

            if (
                !flash
                || flash.classList.contains(
                    "is-hiding"
                )
            ) {

                return;

            }


            flash.classList.add(
                "is-hiding"
            );


            window.setTimeout(
                () => {

                    flash.remove();


                    const container =
                        document.getElementById(
                            "flashContainer"
                        );


                    if (
                        container
                        && !container.children.length
                    ) {

                        container.remove();

                    }

                },
                450
            );

        }


        /* =================================================
           INITIALIZE
           ================================================= */

        flashMessages.forEach(
            (flash, index) => {

                const category =
                    flash.dataset.category
                    || "info";


                /*
                 * Error diberi waktu sedikit lebih lama.
                 */

                const duration =
                    category === "error"
                        ? 7000
                        : 4500;


                /*
                 * Sedikit stagger jika ada
                 * beberapa notification.
                 */

                window.setTimeout(
                    () => {

                        flash.classList.add(
                            "is-visible"
                        );

                    },
                    index * 100
                );


                /*
                 * Auto dismiss.
                 */

                const autoDismiss =
                    window.setTimeout(
                        () => {

                            removeFlash(
                                flash
                            );

                        },
                        duration
                    );


                /*
                 * Manual close.
                 */

                const closeButton =
                    flash.querySelector(
                        "[data-flash-close]"
                    );


                if (closeButton) {

                    closeButton.addEventListener(
                        "click",
                        () => {

                            window.clearTimeout(
                                autoDismiss
                            );


                            removeFlash(
                                flash
                            );

                        }
                    );

                }

            }
        );

    }
);