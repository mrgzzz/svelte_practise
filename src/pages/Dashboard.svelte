<script>
  import { onMount } from 'svelte';
  import Info from '../dashboard/Info.svelte';
  import Filters from '../dashboard/Filters.svelte';
  import Table from '../dashboard/Table.svelte';
  import ModalCreateVehicle from '../modals/ModalCreateVehicle.svelte';
  import ModalOpenVehicle from '../modals/ModalOpenVehicle.svelte';
  import { api } from '../lib/api.js';

  let isCreateVehicleOpen = $state(false);
  let isOpenVehicle = $state(false);
  let selectedVehicle = $state(null);

  let vehicles = $state([]);
  let brand = $state('');
  let category = $state('');

  async function reloadVehicles() {
    try {
      vehicles = await api.getVehicles();
    } catch (e) {
      console.error('getVehicles:', e);
    }
  }

  onMount(reloadVehicles);
</script>

<section id="dashboard" class="page active">
  <h1>Дашборд</h1>
  <p>Сводка по транспортным средствам</p>

  <Info />

  <div class="knopochka">
    <button onclick={() => isCreateVehicleOpen = true}>Создать</button>
  </div>
  <ModalCreateVehicle bind:open={isCreateVehicleOpen} onCreated={reloadVehicles} />

  <Filters bind:brand bind:category />

  <Table
    {vehicles}
    {brand}
    {category}
    onOpenVehicle={(v) => { selectedVehicle = v; isOpenVehicle = true; }}
  />

  <ModalOpenVehicle
    bind:open={isOpenVehicle}
    bind:vehicle={selectedVehicle}
    onSaved={reloadVehicles}
  />
</section>