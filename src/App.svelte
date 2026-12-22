<script>
  import Sidenav from './components/Sidenav.svelte';
  import Dashboard from './pages/Dashboard.svelte';
  import Trips from './pages/Trips.svelte';
  import Repairs from './pages/Repairs.svelte';
  import Journal from './pages/Journal.svelte';

  let activePage = 'dashboard';
</script>

<div class="main">
  <Sidenav bind:activePage />

  <div id="Dashboard" class="dashboard">
    {#if activePage === 'dashboard'}
      <Dashboard />
    {:else if activePage === 'trips'}
      <Trips />
    {:else if activePage === 'repairs'}
      <Repairs />
    {:else if activePage === 'journal'}
      <Journal />
    {/if}
  </div>
</div>