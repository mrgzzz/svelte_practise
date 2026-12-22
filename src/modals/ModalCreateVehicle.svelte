<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), onCreated } = $props();

  let brand = $state('');
  let model = $state('');
  let year = $state('');
  let color = $state('');
  let category = $state('B');
  let status = $state('Свободен');
  let photo_url = $state('');

  let parkingLots = $state([]);
  let serviceStations = $state([]);
  let location_type = $state('');
  let location_id = $state('');

  $effect(() => {
    if (open) {
      if (parkingLots.length === 0)
        api.getParkingLots().then(l => parkingLots = l).catch(console.error);
      if (serviceStations.length === 0)
        api.getServiceStations().then(l => serviceStations = l).catch(console.error);
    }
  });

  async function saveVehicle() {
    try {
      await api.createVehicle({
        brand,
        model,
        year: year ? Number(year) : null,
        color,
        category,
        status,
        photo_url: photo_url || null,
        location_type: status === 'В рейсе' ? null : (location_type || null),
        location_id:   status === 'В рейсе' || !location_type || !location_id
                        ? null : Number(location_id),
      });
      open = false;
      onCreated?.();
    } catch (e) {
      console.error('createVehicle:', e);
    }
  }
</script>

<Modal bind:open title='Создание записи ТС'>
  <div class="modalCreate-text-n-image">
    <div class="modalCreate-image">
      <input type="file">
      <img style="display: none;" alt="preview">
    </div>

    <div class="modalCreate-text">
      <label>Марка
        <input type="text" bind:value={brand} placeholder="Toyota">
      </label>
      <label>Модель
        <input type="text" bind:value={model} placeholder="RAV4">
      </label>
      <label>Год выпуска
        <input type="text" bind:value={year} placeholder="2026">
      </label>
      <label>Цвет
        <input type="text" bind:value={color} placeholder="Белый">
      </label>
      <label>Категория
        <select bind:value={category}>
          <option value="B">B</option>
          <option value="C">C</option>
          <option value="D">D</option>
          <option value="E">E</option>
        </select>
      </label>
      <label>Статус
        <select bind:value={status}>
          <option value="Свободен">Свободен</option>
          <option value="В рейсе">В рейсе</option>
          <option value="В ремонте">В ремонте</option>
        </select>
      </label>

      {#if status !== 'В рейсе'}
        <label>Где находится
          <select bind:value={location_type}>
            <option value="">Не задано</option>
            <option value="parking">Парковка</option>
            <option value="station">СТО</option>
          </select>
        </label>

        {#if location_type === 'parking'}
          <label>Парковка
            <select bind:value={location_id}>
              <option value="">Выберите</option>
              {#each parkingLots as p (p.id)}
                <option value={p.id}>{p.name} — {p.address}</option>
              {/each}
            </select>
          </label>
        {:else if location_type === 'station'}
          <label>СТО
            <select bind:value={location_id}>
              <option value="">Выберите</option>
              {#each serviceStations as s (s.id)}
                <option value={s.id}>{s.name} — {s.address}</option>
              {/each}
            </select>
          </label>
        {/if}
      {/if}
    </div>
  </div>

  <div class="modalCreate-buttons">
    <button onclick={saveVehicle}>Сохранить</button>
    <button onclick={() => open = false}>Отмена</button>
  </div>
</Modal>