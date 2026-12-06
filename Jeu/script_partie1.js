// chemins des images (dans le même dossier que ce HTML)
var image1 = "cour.jpg";
var image2 = "foyer.jpg";
var image3 = "salle_etude.jpg";
var image4 = "toilette_droite.jpg";
var image5 = "toilette_gauche.jpg";
var image6 = "fin3.jpg";
var image7 = "Bloc_S.jpg";
var image8 = "Lucas.jpg";
var image9 = "étude2_sodas.jpg";
var image10 = "fin.jpg";
var image11 = "fin2.jpg";
var image12 = "fin3.jpg";
var image13 = "clique1.jpg";
var image14 = "clique2.jpg";
var image15 = "deuxieme_partie.jpg";

var videoDefault = "";

var FinFoyer = FinInsister = FinLucas = FinMao = FinPause = FinSpaek = FinToilletteGauche = FinConseilNerd = false;

var currentImage = image1;

var soda = 0;
var clique = 0;

function clickAnimation() {
    if (clique == 0) {
        var previousImage = currentImage;
        currentImage = image13;
        document.getElementById("image").src = currentImage;
        setTimeout(function () {
            currentImage = previousImage;
            document.getElementById("image").src = currentImage;
        }, 3000);
        clique = 1;
    } else {
        var previousImage = currentImage;
        currentImage = image14;
        document.getElementById("image").src = currentImage;
        setTimeout(function () {
            currentImage = previousImage;
            document.getElementById("image").src = currentImage;
        }, 3000);
        clique = 0;
    }
    return;
}


function lancervideo(videoSrc, imageFin) {
    currentImage = imageFin;
    var video = document.getElementById("video");
    video.src = videoSrc;
    video.play();

    function onEnded() {
        document.getElementById("image").src = currentImage;
        video.src = videoDefault;
        video.removeEventListener('ended', onEnded);
    }
    video.addEventListener('ended', onEnded);
}

function chargerImage(imageSrc, texte) {
    currentImage = imageSrc;
    document.getElementById("image").src = currentImage;
    document.getElementById("texte").innerText = texte;
    document.getElementById('texte').style.color = 'red';
}

function change_area() {
    var targetUrl = new URL("transition_partie1.html", window.location.href).href;

    var zone1 = document.getElementById('1');
    zone1.removeAttribute('onclick');
    zone1.style.cursor = "pointer";
    zone1.onclick = function () { window.location.href = targetUrl; };

    var zone2 = document.getElementById('2');
    zone2.removeAttribute('onclick');
    zone2.style.cursor = "pointer";
    zone2.onclick = function () { window.location.href = targetUrl; };

    var zone3 = document.getElementById('3');
    zone3.removeAttribute('onclick');
    zone3.style.cursor = "pointer";
    zone3.onclick = function () { window.location.href = targetUrl; };

    var zone4 = document.getElementById('4');
    zone4.removeAttribute('onclick');
    zone4.style.cursor = "pointer";
    zone4.onclick = function () { window.location.href = targetUrl; };

    var zone5 = document.getElementById('5');
    zone5.removeAttribute('onclick');
    zone5.style.cursor = "pointer";
    zone5.onclick = function () { window.location.href = targetUrl; };
}

function fonction1() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === image2) {
            FinMao = true;
            lancervideo("Mao.mp4", image6);
        } else if (currentImage === image1) {
            lancervideo("BlocS.mp4", image7);
            chargerImage(image7, "Tu es dans le bloc S.");
        }
    }
}

function fonction2() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === image1) {
            chargerImage(image4, "Tu es dans les toilettes de droite.");
        } else if (currentImage == image5) {
            FinToilletteGauche = true;
            lancervideo("toilette_gauche4.mp4", image12);
        } else if (currentImage == image7) {
            if (FinFoyer && FinInsister && FinLucas && FinMao && FinPause && FinSpaek && FinToilletteGauche && FinConseilNerd) {
                chargerImage(image15, "Tu es de retour dans la cour.");
                change_area();
            } else {
                chargerImage(image1, "Tu es de retour dans la cour.");
            }
        } else if (currentImage == image9) {
            soda = 1;
            chargerImage(image3, "Vous venez de prendre un soda !");
        }
    }
}

function fonction3() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === image1) {
            chargerImage(soda == 1 ? image3 : image9, "Tu es dans l'étude 2.");
        } else if (currentImage === image5 || currentImage == image3 || currentImage == image9) {
            if (FinFoyer && FinInsister && FinLucas && FinMao && FinPause && FinSpaek && FinToilletteGauche && FinConseilNerd) {
                chargerImage(image15, "Tu es de retour dans la cour.");
                change_area();
            } else {
                chargerImage(image1, "Tu es de retour dans la cour.");
            }
        } else if (currentImage == image2) {
            FinFoyer = true;
            lancervideo("foyer.mp4", image12);
        } else if (currentImage == image4) {
            FinSpaek = true;
            lancervideo("Spaek.mp4", image12);
        } else if (currentImage == image7) {
            FinConseilNerd = true;
            lancervideo("ConseilNerd.mp4", image12);
        }
    }
}

function fonction4() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === image1) {
            chargerImage(image5, "Tu es dans les toilettes de gauche.");
        } else if (currentImage === image2) {
            if (soda == 1) {
                FinLucas = true;
                lancervideo("Lucas.mp4", image10);
            } else {
                chargerImage(image8, "Tu es dans le foyer.");
            }
        }
    }
}

function fonction5() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === image1) {
            chargerImage(image2, "Tu es dans le foyer.");
        } else if (currentImage == image5) {
            FinPause = true;
            lancervideo("Pause.mp4", image12);
        } else if (currentImage == image7) {
            FinInsister = true;
            lancervideo("Insister.mp4", image11);
        } else if (currentImage == image8) {
            chargerImage(image2, "Tu es de retour dans le foyer.");
        } else if ([image2, image4, image6, image10, image9, image11, image12].includes(currentImage)) {
            if (currentImage === image10 || currentImage === image11 || currentImage === image12) soda = 0;
            if (FinFoyer && FinInsister && FinLucas && FinMao && FinPause && FinSpaek && FinToilletteGauche && FinConseilNerd) {
                chargerImage(image15, "Tu es de retour dans la cour.");
                change_area();
            } else {
                chargerImage(image1, "Tu es de retour dans la cour.");
            }
        }
    }
}
