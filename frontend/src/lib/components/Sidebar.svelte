<script lang="ts">
	import { createEventDispatcher } from 'svelte';
	import SettingsModal from './SettingsModal.svelte';

	const dispatch = createEventDispatcher();
	
	let settingsOpen = false;

	function handleClose() {
		dispatch('close');
	}
	
	function openSettings() {
		settingsOpen = true;
	}
</script>

<aside class="sidebar">
	<div class="sidebar-header">
		<h1 class="title">minibot</h1>
		<button class="close-btn" on:click={handleClose} aria-label="사이드바 닫기">
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
				<path
					d="M15 5L5 15M5 5L15 15"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
		</button>
	</div>

	<nav class="nav">
		<button class="nav-item">
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
				<path
					d="M10 3V17M3 10H17"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
				/>
			</svg>
			<span>새 채팅</span>
		</button>
		<button class="nav-item">
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
				<path
					d="M10 2L3 7V17C3 17.5304 3.21071 18.0391 3.58579 18.4142C3.96086 18.7893 4.46957 19 5 19H15C15.5304 19 16.0391 18.7893 16.4142 18.4142C16.7893 18.0391 17 17.5304 17 17V7L10 2Z"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
			<span>MCP 설정</span>
		</button>
		<button class="nav-item">
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
				<path
					d="M3 10L7 14L17 4"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
			<span>워크플로우</span>
		</button>
		<button class="nav-item">
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
				<path
					d="M4 4H16V16H4V4Z"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
			<span>아카이브</span>
		</button>
	</nav>

	<div class="section">
		<h2 class="section-title">에이전트</h2>
		<button class="agent-btn">
			<span>에이전트 생성</span>
			<svg width="16" height="16" viewBox="0 0 16 16" fill="none">
				<path
					d="M6 12L10 8L6 4"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
		</button>
		<p class="agent-desc">Create your own specialized AI agent or select from shared agents in the Agents page</p>
	</div>

	<div class="section">
		<h2 class="section-title">이전</h2>
		<button class="nav-item">New Chat</button>
	</div>

	<div class="sidebar-footer">
		<button class="nav-item settings-btn" on:click={openSettings}>
			<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
				<path
					d="M10 12C11.1046 12 12 11.1046 12 10C12 8.89543 11.1046 8 10 8C8.89543 8 8 8.89543 8 10C8 11.1046 8.89543 12 10 12Z"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
				<path
					d="M10 2V4M10 16V18M18 10H16M4 10H2M15.6569 4.34315L14.2426 5.75736M5.75736 14.2426L4.34315 15.6569M15.6569 15.6569L14.2426 14.2426M5.75736 5.75736L4.34315 4.34315"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
			<span>설정</span>
		</button>
		<div class="user-profile">
			<div class="user-avatar">유진</div>
			<div class="user-info">
				<div class="user-name">정유진</div>
				<div class="user-email">parvaavis867@gmail.com</div>
			</div>
			<svg width="16" height="16" viewBox="0 0 16 16" fill="none">
				<path
					d="M4 6L8 10L12 6"
					stroke="currentColor"
					stroke-width="2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
			</svg>
		</div>
	</div>
</aside>

<SettingsModal bind:open={settingsOpen} on:close={() => settingsOpen = false} />

<style>
	.sidebar {
		width: 280px;
		height: 100vh;
		background-color: var(--bg-secondary);
		border-right: 1px solid var(--border-color);
		display: flex;
		flex-direction: column;
		padding: 20px;
		overflow-y: auto;
	}

	.sidebar-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 24px;
	}

	.title {
		font-size: 20px;
		font-weight: 600;
		color: var(--text-primary);
	}

	.close-btn {
		background: none;
		border: none;
		color: var(--text-secondary);
		cursor: pointer;
		padding: 4px;
		display: flex;
		align-items: center;
		justify-content: center;
		border-radius: 4px;
		transition: background-color 0.2s, color 0.2s;
	}

	.close-btn:hover {
		background-color: var(--bg-tertiary);
		color: var(--text-primary);
	}

	.nav {
		display: flex;
		flex-direction: column;
		gap: 4px;
		margin-bottom: 24px;
	}

	.nav-item {
		display: flex;
		align-items: center;
		gap: 12px;
		padding: 10px 12px;
		background: none;
		border: none;
		color: var(--text-secondary);
		cursor: pointer;
		border-radius: 8px;
		transition: background-color 0.2s, color 0.2s;
		font-size: 14px;
		text-align: left;
	}

	.nav-item:hover {
		background-color: var(--bg-tertiary);
		color: var(--text-primary);
	}

	.section {
		margin-bottom: 24px;
	}

	.section-title {
		font-size: 12px;
		font-weight: 600;
		color: var(--text-secondary);
		text-transform: uppercase;
		letter-spacing: 0.5px;
		margin-bottom: 12px;
	}

	.agent-btn {
		display: flex;
		align-items: center;
		justify-content: space-between;
		width: 100%;
		padding: 12px;
		background-color: var(--bg-tertiary);
		border: 1px solid var(--border-color);
		border-radius: 8px;
		color: var(--text-primary);
		cursor: pointer;
		font-size: 14px;
		margin-bottom: 8px;
		transition: background-color 0.2s, border-color 0.2s;
	}

	.agent-btn:hover {
		background-color: var(--border-color);
		border-color: var(--accent-color);
	}

	.agent-desc {
		font-size: 12px;
		color: var(--text-secondary);
		line-height: 1.5;
	}

	.sidebar-footer {
		margin-top: auto;
		padding-top: 20px;
		border-top: 1px solid var(--border-color);
	}

	.settings-btn {
		margin-bottom: 12px;
	}

	.user-profile {
		display: flex;
		align-items: center;
		gap: 12px;
		padding: 8px;
		border-radius: 8px;
		cursor: pointer;
		transition: background-color 0.2s;
	}

	.user-profile:hover {
		background-color: var(--bg-tertiary);
	}

	.user-avatar {
		width: 36px;
		height: 36px;
		border-radius: 50%;
		background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
		display: flex;
		align-items: center;
		justify-content: center;
		color: white;
		font-weight: 600;
		font-size: 14px;
		flex-shrink: 0;
	}

	.user-info {
		flex: 1;
		min-width: 0;
	}

	.user-name {
		font-size: 14px;
		font-weight: 500;
		color: var(--text-primary);
		margin-bottom: 2px;
	}

	.user-email {
		font-size: 12px;
		color: var(--text-secondary);
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
	}
</style>

