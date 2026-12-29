class Nav extends HTMLElement {
  constructor() {
    super();
  }

  connectedCallback() {
    this.innerHTML = `
      <nav>
          <a href="/" onclick="save_state()">
              <button type="button">home</button>
          </a>

          <a href="/hardware" onclick="save_state()">
              <button type="button">hardware</button>
          </a>

          <a href="/posts" onclick="save_state()">
              <button type="button">postz</button>
          </a>

          <a href="/links" onclick="save_state()">
              <button type="button">linkz</button>
          </a>

          <a href="/guestbook" onclick="save_state()">
              <button type="button">guestbook</button>
          </a>
      </nav>
    `;
  }
}

class Footer extends HTMLElement {
  constructor() {
    super();
  }

  connectedCallback() {
    this.innerHTML = `
      <footer>
          <p>© 2026 frankom</p>
      </footer>

      <a href="/admin/login">
          <button type="button" id="admin">admin</button>
      </a>
    `;
  }
}

class MusicPlayer extends HTMLElement {
  constructor() {
    super();
  }

  connectedCallback() {
    this.innerHTML = `
      <aside>
          <p id="song-title">Loading...</p>
          <label for="song-playback" id="song-current-time"></label>
          <input type="range" value="0" min="0" id="song-playback" name="song-playback" class="slider">
          <label for="song-playback" id="song-duration"></label>

          <br>
          <div>
              <img src="/static/res/img/volume.png" alt="volume" onclick="show_volume_slider()" id="song-volume-btn">
              <input type="range" name="song-volume" id="song-volume" value="100" min="0" max="100" step="5" class="slider">
          </div>

          <img src="/static/res/img/play.png" alt="play" onclick="play()">
          <img src="/static/res/img/pause.png" alt="pause" onclick="pause()">
          <img src="/static/res/img/next.png" alt="next" onclick="new_song()">

          <audio>
              <source src="" type="audio/mpeg">
          </audio>
      </aside>
    `;
  }
}

class AdminNav extends HTMLElement {
  constructor() {
    super();
  }

  connectedCallback() {
    this.innerHTML = `
      <nav>
          <a href="/admin/guestbook">
              <button type="button">guestbook</button>
          </a>

          <a href="/admin/posts">
              <button type="button">posts</button>
          </a>
      </nav>
    `;
  }
}

customElements.define("frankom-nav", Nav);
customElements.define("frankom-admin-nav", AdminNav);
customElements.define("frankom-footer", Footer);
customElements.define("frankom-music", MusicPlayer);
