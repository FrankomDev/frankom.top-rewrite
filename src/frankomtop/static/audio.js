const songs = [
  {
    "title": "Deftones - Passenger",
    "src": "/static/res/music/passenger.mp3"
  },
  {
    "title": "Fried By Fluoride - The Love I Lost",
    "src": "/static/res/music/the_love_i_lost.mp3"
  },
];

// preload songs
for (let s of songs) {
  fetch(s.src);
}

let last_song = -1;
let playing = false;

const audio = document.querySelector("audio");

const title = document.getElementById("song-title");
const playback = document.getElementById("song-playback");
const duration = document.getElementById("song-duration");
const current_time = document.getElementById("song-current-time");
const volume = document.getElementById("song-volume");
update_slider(volume);

function play() {
  audio.play();
  playing = true;
}

function pause() {
  audio.pause();
  playing = false;
}

function update_slider(slider) {
  let val = (Number(slider.value) / Number(slider.max)) * 100;
  if (isNaN(val))
    val = 0;

  slider.style.setProperty("--progress", `${Math.round(val)}%`);
}

function show_volume_slider() {
  if (volume.style.display == "")
    volume.style.display = "block";
  else
    volume.style.display = "";
}

function change_volume() {
  audio.volume = Number(volume.value) / 100;
  update_slider(volume);
}

volume.addEventListener("input", change_volume);

function load_song(index) {
  title.textContent = songs[index].title;
  audio.src = songs[index].src;
  last_song = index;
}

function random_song() {
  let rand = (Math.random() * songs.length) - 0.01;
  let index = Math.floor(rand);
  if (index == last_song) {
    random_song()
  } else {
    load_song(index);
  }
}

playback.addEventListener("input", function () {
  audio.currentTime = playback.value;
});

function update_duration() {
  playback.max = audio.duration;
  let time_obj = new Date(audio.duration * 1000);
  let secs = time_obj.getSeconds();
  if (secs < 10)
    secs = `0${secs}`;

  if (!isNaN(secs))
    duration.textContent = `${time_obj.getMinutes()}:${secs}`;
  else
    duration.textContent = "0:00";
}

audio.addEventListener("timeupdate", function () {
  update_duration();

  playback.value = audio.currentTime;
  let time_obj = new Date(audio.currentTime * 1000);
  secs = time_obj.getSeconds();
  if (secs < 10)
    secs = `0${secs}`;
  current_time.textContent = `${time_obj.getMinutes()}:${secs}`;

  update_slider(playback);
});

function new_song() {
  random_song();
  current_time.textContent = "0:00";
  update_duration();
  audio.play();
}

audio.addEventListener("ended", new_song);

let storage_song = window.sessionStorage.getItem("song");
let storage_time = window.sessionStorage.getItem("timestamp");
let storage_state = window.sessionStorage.getItem("state");
let volume_state = window.sessionStorage.getItem("volume");
if (volume_state != null) {
  volume.value = volume_state;
} else {
  volume.value = 50;
}
change_volume();

if (storage_song != null && storage_time != null) {
  load_song(Number(storage_song));
  audio.currentTime = Number(storage_time);
  if (storage_state == "true")
    play();
  else
    pause();
} else
  random_song();

function save_state() {
  window.sessionStorage.setItem("song", last_song);
  window.sessionStorage.setItem("timestamp", audio.currentTime);
  window.sessionStorage.setItem("state", playing);
  window.sessionStorage.setItem("volume", volume.value);
}
