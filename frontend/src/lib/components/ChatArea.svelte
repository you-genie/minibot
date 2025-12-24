<script lang="ts">
	import { createEventDispatcher } from 'svelte';

	export let sidebarOpen: boolean;

	const dispatch = createEventDispatcher();

	function toggleSidebar() {
		dispatch('toggleSidebar');
	}
</script>

<main class="chat-area">
	<div class="chat-header">
		{#if !sidebarOpen}
			<button class="menu-btn" on:click={toggleSidebar} aria-label="사이드바 열기">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path
						d="M3 5H17M3 10H17M3 15H17"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
					/>
				</svg>
			</button>
		{/if}
		<div class="header-icons">
			<button class="icon-btn" aria-label="문서">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path
						d="M4 4C4 3.46957 4.21071 2.96086 4.58579 2.58579C4.96086 2.21071 5.46957 2 6 2H10L14 6V16C14 16.5304 13.7893 17.0391 13.4142 17.4142C13.0391 17.7893 12.5304 18 12 18H6C5.46957 18 4.96086 17.7893 4.58579 17.4142C4.21071 17.0391 4 16.5304 4 16V4Z"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
					<path d="M10 2V6H14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
				</svg>
			</button>
			<button class="icon-btn" aria-label="파형">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path
						d="M3 10H7L9 6L11 14L13 10H17"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
				</svg>
			</button>
			<button class="icon-btn" aria-label="채팅">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path
						d="M17 9C17 13.4183 13.4183 17 9 17C7.89543 17 6.86642 16.6669 6 16.101L3 17L3.899 14C3.33309 13.1336 3 12.1046 3 11C3 6.58172 6.58172 3 11 3C15.4183 3 17 6.58172 17 9Z"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
				</svg>
			</button>
		</div>
	</div>

	<div class="chat-content">
		<div class="greeting">
			<h2>정유진님, 또 보니 반가워요.</h2>
		</div>
	</div>

	<div class="chat-input-container">
		<div class="input-toolbar">
			<button class="tool-btn" aria-label="추가">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path d="M10 3V17M3 10H17" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
				</svg>
			</button>
			<button class="tool-btn" aria-label="링크">
				<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
					<path
						d="M8 10C8 9.46957 8.21071 8.96086 8.58579 8.58579C8.96086 8.21071 9.46957 8 10 8H12C12.5304 8 13.0391 8.21071 13.4142 8.58579C13.7893 8.96086 14 9.46957 14 10V12C14 12.5304 13.7893 13.0391 13.4142 13.4142C13.0391 13.7893 12.5304 14 12 14H10C9.46957 14 8.96086 13.7893 8.58579 13.4142C8.21071 13.0391 8 12.5304 8 12V10Z"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
				</svg>
			</button>
			<button class="tool-btn tools-btn">Tools 2</button>
		</div>
		<div class="input-wrapper">
			<input
				type="text"
				class="chat-input"
				placeholder="아무거나 물어보거나 @mention 하세요"
			/>
			<div class="input-actions">
				<select class="model-select">
					<option>gemma3:1b</option>
				</select>
				<button class="send-btn" aria-label="전송">
					<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
						<path
							d="M3 10H17M17 10L12 5M17 10L12 15"
							stroke="currentColor"
							stroke-width="2"
							stroke-linecap="round"
							stroke-linejoin="round"
						/>
					</svg>
				</button>
			</div>
		</div>
	</div>
</main>

<style>
	.chat-area {
		flex: 1;
		display: flex;
		flex-direction: column;
		height: 100vh;
		background-color: var(--bg-primary);
	}

	.chat-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 16px 24px;
		border-bottom: 1px solid var(--border-color);
	}

	.menu-btn {
		background: none;
		border: none;
		color: var(--text-secondary);
		cursor: pointer;
		padding: 8px;
		display: flex;
		align-items: center;
		justify-content: center;
		border-radius: 6px;
		transition: background-color 0.2s, color 0.2s;
		margin-right: 12px;
	}

	.menu-btn:hover {
		background-color: var(--bg-tertiary);
		color: var(--text-primary);
	}

	.header-icons {
		display: flex;
		gap: 8px;
	}

	.icon-btn {
		background: none;
		border: none;
		color: var(--text-secondary);
		cursor: pointer;
		padding: 8px;
		display: flex;
		align-items: center;
		justify-content: center;
		border-radius: 6px;
		transition: background-color 0.2s, color 0.2s;
	}

	.icon-btn:hover {
		background-color: var(--bg-tertiary);
		color: var(--text-primary);
	}

	.chat-content {
		flex: 1;
		display: flex;
		align-items: center;
		justify-content: center;
		padding: 40px;
		overflow-y: auto;
	}

	.greeting h2 {
		font-size: 32px;
		font-weight: 500;
		color: var(--text-primary);
		text-align: center;
	}

	.chat-input-container {
		padding: 20px 24px;
		border-top: 1px solid var(--border-color);
	}

	.input-toolbar {
		display: flex;
		gap: 8px;
		margin-bottom: 12px;
	}

	.tool-btn {
		background: none;
		border: 1px solid var(--border-color);
		color: var(--text-secondary);
		cursor: pointer;
		padding: 6px 12px;
		border-radius: 6px;
		font-size: 13px;
		display: flex;
		align-items: center;
		justify-content: center;
		transition: background-color 0.2s, border-color 0.2s, color 0.2s;
	}

	.tool-btn:hover {
		background-color: var(--bg-tertiary);
		border-color: var(--accent-color);
		color: var(--text-primary);
	}

	.tools-btn {
		padding: 6px 12px;
	}

	.input-wrapper {
		display: flex;
		align-items: center;
		gap: 12px;
		background-color: var(--bg-secondary);
		border: 1px solid var(--border-color);
		border-radius: 12px;
		padding: 12px 16px;
		transition: border-color 0.2s;
	}

	.input-wrapper:focus-within {
		border-color: var(--accent-color);
	}

	.chat-input {
		flex: 1;
		background: none;
		border: none;
		color: var(--text-primary);
		font-size: 15px;
		outline: none;
	}

	.chat-input::placeholder {
		color: var(--text-secondary);
	}

	.input-actions {
		display: flex;
		align-items: center;
		gap: 8px;
	}

	.model-select {
		background-color: var(--bg-tertiary);
		border: 1px solid var(--border-color);
		color: var(--text-primary);
		padding: 6px 10px;
		border-radius: 6px;
		font-size: 13px;
		cursor: pointer;
		outline: none;
		transition: border-color 0.2s;
	}

	.model-select:hover {
		border-color: var(--accent-color);
	}

	.send-btn {
		background: none;
		border: none;
		color: var(--accent-color);
		cursor: pointer;
		padding: 6px;
		display: flex;
		align-items: center;
		justify-content: center;
		border-radius: 6px;
		transition: background-color 0.2s, transform 0.2s;
	}

	.send-btn:hover {
		background-color: var(--bg-tertiary);
		transform: translateX(2px);
	}
</style>

