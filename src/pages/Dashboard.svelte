<script>
  import Info from '../dashboard/Info.svelte';
  import Filters from '../dashboard/Filters.svelte';
  import Table from '../dashboard/Table.svelte';
  import ModalCreateVehicle from '../modals/ModalCreateVehicle.svelte';
  import OpenModal from '../modals/ModalOpenVehicle.svelte';

  let isCreateVehicleOpen = $state(false);
  let isOpenVehicle = $state(false);
  let selectedVehicle = $state(null);

  let vehicles = $state([
    { id: 1, name: 'Toyota celica', brand: 'toyota', category: 'B' },
    { id: 2, name: 'Ford Focus', brand: 'ford', category: 'B' }
  ]);

  let brand = $state('');
  let category = $state('');
</script>

<section id="dashboard" class="page active">
  <h1>Дашборд</h1>
  <p>Сводка по транспортным средствам</p>

  <Info />

  <div class="knopochka">
    <button onclick={() => isCreateVehicleOpen = true}>Создать</button>
  </div>
  <ModalCreateVehicle bind:open={isCreateVehicleOpen} />

  <Filters bind:brand bind:category />

  <Table
    {vehicles}
    {brand}
    {category}
    onOpenVehicle={(v) => { selectedVehicle = v; isOpenVehicle = true; }}
  />

  <OpenModal bind:open={isOpenVehicle} bind:vehicle={selectedVehicle} />
</section>