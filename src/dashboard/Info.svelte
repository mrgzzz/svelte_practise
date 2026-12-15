<script>
  import ModalCalendar from '../modals/ModalCalendar.svelte';

  let isCalendarOpen = $state(false);

  let today = new Date();
  const dayMonth = today.toLocaleDateString('ru-RU', {
    day: 'numeric',
    month: 'long'
  })
</script>

<div class="info">
  <div class="repair">
    <h3>В рейсах</h3>
    <p>0</p>
  </div>
  <div class="repair">
    <h3>В ремонте</h3>
    <p>0</p>
  </div>
  <div class="repair">
    <div class="strlch">
      <h3>Затрачено на ТО</h3>
      <button onclick={() => isCalendarOpen = true} id="btnstrl">{dayMonth}</button>
    </div>
    <p>0</p>
  </div>
</div>

<ModalCalendar bind:open={isCalendarOpen} />