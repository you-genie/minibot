<script lang="ts">
	import { writable } from 'svelte/store';
	import Sidebar from './Sidebar.svelte';
	import ChatArea from './ChatArea.svelte';

	const sidebarOpen = writable(true);
</script>

<div class="layout">
	{#if $sidebarOpen}
		<Sidebar on:close={() => sidebarOpen.set(false)} />
	{/if}
	<ChatArea sidebarOpen={$sidebarOpen} on:toggleSidebar={() => sidebarOpen.set(!$sidebarOpen)} />
</div>

<style>
	.layout {
		display: flex;
		width: 100vw;
		height: 100vh;
		background-color: var(--bg-primary);
	}
</style>

