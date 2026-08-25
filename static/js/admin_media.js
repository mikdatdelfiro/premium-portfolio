"use strict";


document.addEventListener(
    "DOMContentLoaded",
    () => {

        const coverInput =
            document.getElementById(
                "coverImageInput"
            );


        const coverPreview =
            document.getElementById(
                "coverPreview"
            );


        const galleryInput =
            document.getElementById(
                "galleryImagesInput"
            );


        const galleryPreview =
            document.getElementById(
                "galleryPreview"
            );


        /* =====================================
           COVER PREVIEW
           ===================================== */

        if (
            coverInput &&
            coverPreview
        ) {

            coverInput.addEventListener(
                "change",
                () => {

                    const file =
                        coverInput.files[0];


                    if (!file) {
                        return;
                    }


                    const url =
                        URL.createObjectURL(
                            file
                        );


                    coverPreview.innerHTML =
                        "";


                    const image =
                        document.createElement(
                            "img"
                        );


                    image.src = url;

                    image.alt =
                        "Cover preview";


                    image.addEventListener(
                        "load",
                        () => {

                            URL.revokeObjectURL(
                                url
                            );

                        },
                        {
                            once: true
                        }
                    );


                    coverPreview.appendChild(
                        image
                    );

                }
            );

        }


        /* =====================================
           GALLERY PREVIEW
           ===================================== */

        if (
            galleryInput &&
            galleryPreview
        ) {

            galleryInput.addEventListener(
                "change",
                () => {

                    galleryPreview.innerHTML =
                        "";


                    const files =
                        Array.from(
                            galleryInput.files
                        );


                    files.forEach(
                        (file) => {

                            const url =
                                URL.createObjectURL(
                                    file
                                );


                            const item =
                                document.createElement(
                                    "div"
                                );


                            const image =
                                document.createElement(
                                    "img"
                                );


                            image.src = url;

                            image.alt =
                                "Gallery preview";


                            image.addEventListener(
                                "load",
                                () => {

                                    URL.revokeObjectURL(
                                        url
                                    );

                                },
                                {
                                    once: true
                                }
                            );


                            item.appendChild(
                                image
                            );


                            galleryPreview.appendChild(
                                item
                            );

                        }
                    );

                }
            );

        }

    }
);