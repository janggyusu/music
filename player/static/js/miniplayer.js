const audio = document.getElementById("globalAudio");
const miniPlayer = document.getElementById("miniPlayer");
const miniCover = document.getElementById("miniCover");
const miniTitle = document.getElementById("miniTitle");
const miniArtist = document.getElementById("miniArtist");
const miniPlayPause = document.getElementById("miniPlayPause");
const miniProgressBar = document.getElementById("miniProgressBar");
const miniClose = document.getElementById("miniClose");

// ================================
// 노래 재생 요청 API
// ================================
window.playSong = function(songData) {
    miniCover.src = songData.cover;
    miniTitle.innerText = songData.title;
    miniArtist.innerText = songData.artist;

    audio.src = songData.audio;
    audio.play();

    miniPlayPause.textContent = "⏸";
    miniPlayer.classList.remove("hidden");
};

// ================================
// 재생 / 일시정지
// ================================
miniPlayPause.addEventListener("click", () => {
    if (audio.paused) {
        audio.play();
        miniPlayPause.textContent = "⏸";
    } else {
        audio.pause();
        miniPlayPause.textContent = "▶";
    }
});

// ================================
// 진행바 업데이트
// ================================
audio.addEventListener("timeupdate", () => {
    const percent = (audio.currentTime / audio.duration) * 100;
    miniProgressBar.style.width = percent + "%";
});

// ================================
// 플레이어 닫기
// ================================
miniClose.addEventListener("click", () => {
    audio.pause();
    miniPlayer.classList.add("hidden");
});
