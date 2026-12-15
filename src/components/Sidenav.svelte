<script>
  import { searchQuery } from '../lib/stores.js';

  let { activePage = $bindable() } = $props();

  function changePage(pageName) {
    activePage = pageName;
  }
</script>

<nav id="Sidenav">
  <div class="logo-class">
    <img src="/logo.png" alt="logo">
    <h3>Car archive</h3>
  </div>

  <div class="search-input">
    <input type="text" placeholder="Поиск..." bind:value={$searchQuery}>
  </div>

  <div class="nav-menu">
    <ul>
      <li>
        <a href="#" 
           class:active={activePage === 'dashboard'} 
           onclick={(e) => { e.preventDefault(); changePage('dashboard'); }}>
          Дашборд
        </a>
      </li>
      <li>
        <a href="#" 
           class:active={activePage === 'trips'} 
           onclick={(e) => { e.preventDefault(); changePage('trips'); }}>
          Рейсы
        </a>
      </li>
      <li>
        <a href="#" 
           class:active={activePage === 'repairs'} 
           onclick={(e) => { e.preventDefault(); changePage('repairs'); }}>
          Ремонты
        </a>
      </li>
      <li>
        <a href="#" 
           class:active={activePage === 'journal'} 
           onclick={(e) => { e.preventDefault(); changePage('journal'); }}>
          Журнал операций
        </a>
      </li>
    </ul>
  </div>

  <div class="nav-footer">
    <p>2026 СПК</p>
  </div>
</nav>