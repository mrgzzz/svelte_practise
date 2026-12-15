<script>
  let { open = $bindable(false), title = '', children } = $props();
</script>

{#if open}
  <div class="modal-overlay" onclick={() => open = false}>

    <div class="modal-content" onclick={(e) => e.stopPropagation()}>
      
      <h2>{title}</h2>
      <span class="close-btn" onclick={() => open = false}>&times;</span>

      {@render children?.()}
      
    </div>
  </div>
{/if}

<style>
  .modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(96, 96, 96, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 2000;
  }

  .modal-content {
    background: #fff;
    padding: 24px 50px 40px;
    border-radius: 10px;
    position: relative;
    min-width: 280px;
  }

  .close-btn {
    position: absolute;
    top: 8px;
    right: 12px;
    cursor: pointer;
    font-size: 20px;
    color: #888;
  }
</style>