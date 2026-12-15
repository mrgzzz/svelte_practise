<script>
  let { onOpenRepairs } = $props();
</script>

<div class="TC">
  <table id="repairs-table">
    <thead>
      <tr>
        <th>ID</th>
        <th>ТС</th>
        <th>Тип работ</th>
        <th>Дата</th>
        <th>Стоимость</th>
        <th>Статус</th>
        <th>Действие</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>1</td>
        <td>Toyota celica</td>
        <td>Замена масла</td>
        <td>18.11.2026</td>
        <td>3 500 ₽</td>
        <td>Завершён</td>
        <td><button onclick={onOpenRepairs}>Открыть</button></td>
      </tr>
      <tr>
        <td>2</td>
        <td>Ford Focus</td>
        <td>Тормозные колодки</td>
        <td>4.12.2026</td>
        <td>7 200 ₽</td>
        <td>В работе</td>
        <td><button>Открыть</button></td>
      </tr>
    </tbody>
  </table>
</div>