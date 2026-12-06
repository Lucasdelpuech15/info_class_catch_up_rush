// chemins des images 
var mediateque = "mediateque.jpg";
var mediateque_interieur = "mediateque_interieur.jpg";
var parking = "parking.jpg";
var place_centre_music = "place_centre_music.jpg";
var rond_point = "rond_point.jpg";
var square = "square.jpg";
var image13 = "clique1.jpg";
var image14 = "clique2.jpg";
var rond_point2 = "rond_point2.jpg";
var RueSombreEtLugubre = "rue_sombre_et_lugubre.jpg";
var Rue = "rue.jpg";

// Variables des images de fin spécifiques
var finCalculatrice = "FinCalculatrice.jpg";
var finCouteau = "finCouteau.jpg";
var finDanse = "finDanse.jpg";
var finGun = "FinGun.jpg";
var finNecromancie = "finNecromancie.jpg";
var finNSI = "finNSI.jpg";
var finPoursuite = "FinPoursuite.jpg";
var finToilette = "FinToilette.jpg";
var defaite = "defaite.jpg";

// Vidéos
var videoMediateque = "fin_manuel.mp4";
var videoMediateque2 = "fin_manuel2.mp4";
var videoParking = "video_toilette_parking.mp4";
var videoPlaceCentreMusic = "calculette.mp4";
var videoRueSombreEtLugubre = "rue_sombre_et_lugubre.mp4";
var videoRueSombreEtLugubre1 = "rue_sombre_et_lugubre1.mp4";
var videoRueSombreEtLugubre2 = "rue_sombre_et_lugubre2.mp4";
var videoRueSombreEtLugubre3 = "rue_sombre_et_lugubre3.mp4";
var videoRueSombreEtLugubre4 = "rue_sombre_et_lugubre4.mp4";
var videoRueSombreEtLugubre5 = "rue_sombre_et_lugubre5.mp4";
var videoDefault = null;

// Compteurs de fins
var compteurFinMediateque = false;
var compteurFinMediateque2 = false;
var compteurFinParking = false;
var compteurFinPlaceCentreMusic = false;
var compteurFinRueSombreEtLugubre1 = false;
var compteurFinRueSombreEtLugubre2 = false;
var compteurFinRueSombreEtLugubre3 = false;
var compteurFinRueSombreEtLugubre4 = false;
var compteurFinRueSombreEtLugubre5 = false;


var currentImage = rond_point;
var clique = 0;

function change_area() {
    var targetUrl = new URL("transition.html", window.location.href).href;
    var zone3 = document.getElementById('zone3');
    zone3.removeAttribute('onclick');
    zone3.style.cursor = "pointer";
    zone3.onclick = function () {
        window.location.href = targetUrl;
    };
}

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


function fonction1() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === RueSombreEtLugubre) {
            lancervideo(videoRueSombreEtLugubre1, finGun);
            compteurFinRueSombreEtLugubre1 = true;
        } else if (currentImage === mediateque) {
            chargerImage(square, "Vous êtes dans le square");
        } else if (currentImage === parking) {
            chargerImage(square, "Vous êtes dans le square");
        } else if (currentImage === place_centre_music) {
            lancervideo(videoPlaceCentreMusic, finCalculatrice);
            compteurFinPlaceCentreMusic = true;
        } else if (currentImage === rond_point) {
            chargerImage(square, "Vous êtes dans le square");
        } else if (currentImage === Rue) {
            lancervideo(videoRueSombreEtLugubre, RueSombreEtLugubre);
        }
    }
}


function fonction2() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
    } else {
        if (currentImage === RueSombreEtLugubre) {
            lancervideo(videoRueSombreEtLugubre2, finCouteau);
            compteurFinRueSombreEtLugubre2 = true;
        } else if (currentImage === mediateque) {
            chargerImage(mediateque_interieur, "Vous êtes dans l'intérieur de la médiathèque");
        } else if (currentImage === mediateque_interieur) {
            lancervideo(videoMediateque, finNSI);
            compteurFinMediateque = true;
        } else if (currentImage === square) {
            chargerImage(Rue, "Vous êtes dans la rue");
        } else if (currentImage === Rue) {
            chargerImage(parking, "Vous êtes dans le parking");
        }
    }
}


function fonction3() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
    } else {
        if (currentImage === RueSombreEtLugubre) {
            lancervideo(videoRueSombreEtLugubre3, finPoursuite);
            compteurFinRueSombreEtLugubre3 = true;
        } else if (currentImage === square) {
            chargerImage(parking, "Vous êtes dans le parking");
        } else if (currentImage == parking) {
            compteurFinParking = true;
            lancervideo(videoParking, finToilette);
        }
    }
}


function fonction4() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === RueSombreEtLugubre) {
            lancervideo(videoRueSombreEtLugubre4, finDanse);
            compteurFinRueSombreEtLugubre4 = true;
        } else if (currentImage === square) {
            chargerImage(mediateque, "Vous êtes dans la médiathèque");
        } else if (currentImage === mediateque) {
            chargerImage(place_centre_music, "Vous êtes au conservatoire de musique");
        } else if (currentImage === place_centre_music) {
            chargerImage(mediateque, "Vous êtes dans la médiathèque");
        } else if (currentImage === rond_point) {
            chargerImage(place_centre_music, "Vous êtes au conservatoire de musique");
        } else if (currentImage === parking) {
            chargerImage(Rue, "Vous êtes dans la rue");
        } else if (currentImage === mediateque_interieur) {
            lancervideo(videoMediateque2, finNecromancie);
            compteurFinMediateque2 = true;
        }
    }
}

function fonction5() {
    var video = document.getElementById("video");
    if (!video.paused && !video.ended && video.currentTime > 0) {
        clickAnimation();
        return;
    } else {
        if (currentImage === RueSombreEtLugubre) {
            lancervideo(videoRueSombreEtLugubre5, defaite);
            compteurFinRueSombreEtLugubre5 = true;
        } else if (
            currentImage === defaite ||
            currentImage === finCalculatrice ||
            currentImage === finCouteau ||
            currentImage === finDanse ||
            currentImage === finGun ||
            currentImage === finNecromancie ||
            currentImage === finNSI ||
            currentImage === finPoursuite ||
            currentImage === finToilette
        ) {
            if (
                compteurFinPlaceCentreMusic &&
                compteurFinParking &&
                compteurFinMediateque &&
                compteurFinMediateque2 &&
                compteurFinRueSombreEtLugubre1 &&
                compteurFinRueSombreEtLugubre2 &&
                compteurFinRueSombreEtLugubre3 &&
                compteurFinRueSombreEtLugubre4 &&
                compteurFinRueSombreEtLugubre5 
            ) {
                chargerImage(rond_point2, "Vous êtes au rond point");
                change_area();
            } else {
                chargerImage(rond_point, "Vous êtes au rond point");
            }
        } else if (currentImage === square) {
            chargerImage(rond_point, "Vous êtes au rond point");
        } else if (currentImage === place_centre_music) {
            chargerImage(square, "Vous êtes dans le square");
        } else if (currentImage === Rue) {
            chargerImage(square, "Vous êtes dans le square");
        }
    }
}
