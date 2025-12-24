<script lang="ts">
	import { createEventDispatcher } from 'svelte';
	
	export let open = false;
	
	const dispatch = createEventDispatcher();
	
	let activeTab: 'models' = 'models';
	let showAddModal = false;
	let selectedModelType: 'gemini' | 'openai' | 'claude' | 'azure' | null = null;
	let models: Array<{
		id: string;
		type: 'gemini' | 'openai' | 'claude' | 'azure';
		name: string;
		available_models: string[];
		verified: boolean;
		created_at?: string;
		updated_at?: string;
	}> = [];
	
	let loading = false;
	let error = '';
	let success = '';
	
	let geminiForm = {
		google_api: '',
		google_api_key: ''
	};
	
	let openaiForm = {
		api_key: '',
		base_url: ''
	};
	
	let claudeForm = {
		api_key: ''
	};
	
	let azureForm = {
		api_key: '',
		endpoint: '',
		api_version: '2024-02-15-preview'
	};
	
	function closeModal() {
		open = false;
		dispatch('close');
	}
	
	function openAddModal(type: 'gemini' | 'openai' | 'claude' | 'azure') {
		selectedModelType = type;
		showAddModal = true;
		error = '';
		success = '';
		geminiForm = { google_api: '', google_api_key: '' };
		openaiForm = { api_key: '', base_url: '' };
		claudeForm = { api_key: '' };
		azureForm = { api_key: '', endpoint: '', api_version: '2024-02-15-preview' };
	}
	
	function closeAddModal() {
		showAddModal = false;
		selectedModelType = null;
		error = '';
		success = '';
	}
	
	async function submitGemini() {
		loading = true;
		error = '';
		success = '';
		
		try {
			const response = await fetch('/api/settings/add_gemini', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify(geminiForm)
			});
			
			const data = await response.json();
			
			if (data.success && data.verified) {
				success = data.message;
				closeAddModal();
				await loadModels();
			} else {
				error = data.message || '설정 추가에 실패했습니다.';
			}
		} catch (e) {
			error = '서버와 통신 중 오류가 발생했습니다.';
			console.error(e);
		} finally {
			loading = false;
		}
	}
	
	async function submitOpenAI() {
		loading = true;
		error = '';
		success = '';
		
		try {
			const response = await fetch('/api/settings/add_openai', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify(openaiForm)
			});
			
			const data = await response.json();
			
			if (data.success && data.verified) {
				success = data.message;
				closeAddModal();
				await loadModels();
			} else {
				error = data.message || '설정 추가에 실패했습니다.';
			}
		} catch (e) {
			error = '서버와 통신 중 오류가 발생했습니다.';
			console.error(e);
		} finally {
			loading = false;
		}
	}
	
	async function submitClaude() {
		loading = true;
		error = '';
		success = '';
		
		try {
			const response = await fetch('/api/settings/add_claude', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify(claudeForm)
			});
			
			const data = await response.json();
			
			if (data.success && data.verified) {
				success = data.message;
				closeAddModal();
				await loadModels();
			} else {
				error = data.message || '설정 추가에 실패했습니다.';
			}
		} catch (e) {
			error = '서버와 통신 중 오류가 발생했습니다.';
			console.error(e);
		} finally {
			loading = false;
		}
	}
	
	async function submitAzure() {
		loading = true;
		error = '';
		success = '';
		
		try {
			const response = await fetch('/api/settings/add_azure', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify(azureForm)
			});
			
			const data = await response.json();
			
			if (data.success && data.verified) {
				success = data.message;
				closeAddModal();
				await loadModels();
			} else {
				error = data.message || '설정 추가에 실패했습니다.';
			}
		} catch (e) {
			error = '서버와 통신 중 오류가 발생했습니다.';
			console.error(e);
		} finally {
			loading = false;
		}
	}
	
	async function loadModels() {
		try {
			const response = await fetch('/api/settings/models');
			const data = await response.json();
			models = data.models || [];
		} catch (e) {
			console.error('모델 목록 로드 실패:', e);
		}
	}
	
	function getModelTypeName(type: string): string {
		const names: Record<string, string> = {
			gemini: 'Gemini',
			openai: 'OpenAI',
			claude: 'Claude',
			azure: 'Azure OpenAI'
		};
		return names[type] || type;
	}
	
	$: if (open) {
		loadModels();
	}
</script>

{#if open}
	<div class="modal-overlay" on:click={closeModal} on:keydown={(e) => e.key === 'Escape' && closeModal()}>
		<div class="modal-content" on:click|stopPropagation>
			<div class="modal-header">
				<h2>설정</h2>
				<button class="close-btn" on:click={closeModal} aria-label="닫기">
					<svg width="20" height="20" viewBox="0 0 20 20" fill="none">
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
			
			<div class="modal-body">
				<div class="tabs">
					<button
						class="tab {activeTab === 'models' ? 'active' : ''}"
						on:click={() => activeTab = 'models'}
					>
						모델 관리
					</button>
				</div>
				
				{#if activeTab === 'models'}
					<div class="tab-content">
						<div class="section-header">
							<h3>모델 목록</h3>
							<div class="add-buttons">
								<button class="add-btn" on:click={() => openAddModal('gemini')}>
									+ Gemini
								</button>
								<button class="add-btn" on:click={() => openAddModal('openai')}>
									+ OpenAI
								</button>
								<button class="add-btn" on:click={() => openAddModal('claude')}>
									+ Claude
								</button>
								<button class="add-btn" on:click={() => openAddModal('azure')}>
									+ Azure
								</button>
							</div>
						</div>
						
						{#if models.length === 0}
							<div class="empty-state">
								<p>추가된 모델이 없습니다.</p>
								<p class="empty-hint">위 버튼을 클릭하여 모델을 추가하세요.</p>
							</div>
						{:else}
							<div class="model-list">
								{#each models as model (model.id)}
									<div class="model-item">
										<div class="model-info">
											<div class="model-name">{getModelTypeName(model.type)}</div>
											<div class="model-details">{model.name}</div>
											{#if model.available_models && model.available_models.length > 0}
												<div class="available-models">
													<span class="models-label">사용 가능한 모델:</span>
													<div class="models-list">
														{#each model.available_models.slice(0, 5) as modelName}
															<span class="model-tag">{modelName}</span>
														{/each}
														{#if model.available_models.length > 5}
															<span class="model-tag more">+{model.available_models.length - 5}개 더</span>
														{/if}
													</div>
												</div>
											{/if}
										</div>
										<div class="model-actions">
											{#if model.verified}
												<span class="verified-badge">✓ 검증됨</span>
											{:else}
												<span class="unverified-badge">✗ 미검증</span>
											{/if}
											<button class="edit-btn">수정</button>
										</div>
									</div>
								{/each}
							</div>
						{/if}
					</div>
				{/if}
			</div>
		</div>
	</div>
{/if}

{#if showAddModal && selectedModelType === 'gemini'}
	<div class="modal-overlay" on:click={closeAddModal}>
		<div class="add-modal-content" on:click|stopPropagation>
			<div class="add-modal-header">
				<h3>Gemini 모델 추가</h3>
				<button class="close-btn" on:click={closeAddModal}>×</button>
			</div>
			<div class="add-modal-body">
				{#if error}
					<div class="error-message">{error}</div>
				{/if}
				{#if success}
					<div class="success-message">{success}</div>
				{/if}
				<div class="form-group">
					<label>Google API (선택사항)</label>
					<input type="text" bind:value={geminiForm.google_api} placeholder="선택사항: 기본 URL 사용" />
				</div>
				<div class="form-group">
					<label>Google API Key</label>
					<input type="password" bind:value={geminiForm.google_api_key} placeholder="API 키를 입력하세요" />
				</div>
				<div class="form-actions">
					<button class="cancel-btn" on:click={closeAddModal}>취소</button>
					<button class="submit-btn" on:click={submitGemini} disabled={loading}>
						{loading ? '추가 중...' : '추가'}
					</button>
				</div>
			</div>
		</div>
	</div>
{/if}

{#if showAddModal && selectedModelType === 'openai'}
	<div class="modal-overlay" on:click={closeAddModal}>
		<div class="add-modal-content" on:click|stopPropagation>
			<div class="add-modal-header">
				<h3>OpenAI 모델 추가</h3>
				<button class="close-btn" on:click={closeAddModal}>×</button>
			</div>
			<div class="add-modal-body">
				{#if error}
					<div class="error-message">{error}</div>
				{/if}
				{#if success}
					<div class="success-message">{success}</div>
				{/if}
				<div class="form-group">
					<label>API Key</label>
					<input type="password" bind:value={openaiForm.api_key} placeholder="API 키를 입력하세요" />
				</div>
				<div class="form-group">
					<label>Base URL (선택사항)</label>
					<input type="text" bind:value={openaiForm.base_url} placeholder="선택사항: 기본 URL 사용" />
				</div>
				<div class="form-actions">
					<button class="cancel-btn" on:click={closeAddModal}>취소</button>
					<button class="submit-btn" on:click={submitOpenAI} disabled={loading}>
						{loading ? '추가 중...' : '추가'}
					</button>
				</div>
			</div>
		</div>
	</div>
{/if}

{#if showAddModal && selectedModelType === 'claude'}
	<div class="modal-overlay" on:click={closeAddModal}>
		<div class="add-modal-content" on:click|stopPropagation>
			<div class="add-modal-header">
				<h3>Claude 모델 추가</h3>
				<button class="close-btn" on:click={closeAddModal}>×</button>
			</div>
			<div class="add-modal-body">
				{#if error}
					<div class="error-message">{error}</div>
				{/if}
				{#if success}
					<div class="success-message">{success}</div>
				{/if}
				<div class="form-group">
					<label>API Key</label>
					<input type="password" bind:value={claudeForm.api_key} placeholder="API 키를 입력하세요" />
				</div>
				<div class="form-actions">
					<button class="cancel-btn" on:click={closeAddModal}>취소</button>
					<button class="submit-btn" on:click={submitClaude} disabled={loading}>
						{loading ? '추가 중...' : '추가'}
					</button>
				</div>
			</div>
		</div>
	</div>
{/if}

{#if showAddModal && selectedModelType === 'azure'}
	<div class="modal-overlay" on:click={closeAddModal}>
		<div class="add-modal-content" on:click|stopPropagation>
			<div class="add-modal-header">
				<h3>Azure OpenAI 모델 추가</h3>
				<button class="close-btn" on:click={closeAddModal}>×</button>
			</div>
			<div class="add-modal-body">
				{#if error}
					<div class="error-message">{error}</div>
				{/if}
				{#if success}
					<div class="success-message">{success}</div>
				{/if}
				<div class="form-group">
					<label>API Key</label>
					<input type="password" bind:value={azureForm.api_key} placeholder="API 키를 입력하세요" />
				</div>
				<div class="form-group">
					<label>Endpoint (선택사항)</label>
					<input type="text" bind:value={azureForm.endpoint} placeholder="선택사항: 기본 URL 사용" />
				</div>
				<div class="form-group">
					<label>API Version</label>
					<input type="text" bind:value={azureForm.api_version} placeholder="예: 2024-02-15-preview" />
				</div>
				<div class="form-actions">
					<button class="cancel-btn" on:click={closeAddModal}>취소</button>
					<button class="submit-btn" on:click={submitAzure} disabled={loading}>
						{loading ? '추가 중...' : '추가'}
					</button>
				</div>
			</div>
		</div>
	</div>
{/if}

<style>
	.modal-overlay {
		position: fixed;
		top: 0;
		left: 0;
		right: 0;
		bottom: 0;
		background-color: rgba(0, 0, 0, 0.7);
		display: flex;
		align-items: center;
		justify-content: center;
		z-index: 1000;
	}
	
	.modal-content {
		background-color: var(--bg-secondary);
		border-radius: 12px;
		width: 90%;
		max-width: 800px;
		max-height: 90vh;
		display: flex;
		flex-direction: column;
		box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
	}
	
	.modal-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 24px;
		border-bottom: 1px solid var(--border-color);
	}
	
	.modal-header h2 {
		font-size: 20px;
		font-weight: 600;
		color: var(--text-primary);
		margin: 0;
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
		font-size: 24px;
		line-height: 1;
	}
	
	.close-btn:hover {
		background-color: var(--bg-tertiary);
		color: var(--text-primary);
	}
	
	.modal-body {
		flex: 1;
		overflow-y: auto;
		padding: 24px;
	}
	
	.tabs {
		display: flex;
		gap: 8px;
		margin-bottom: 24px;
		border-bottom: 1px solid var(--border-color);
	}
	
	.tab {
		background: none;
		border: none;
		padding: 12px 16px;
		color: var(--text-secondary);
		cursor: pointer;
		border-bottom: 2px solid transparent;
		transition: color 0.2s, border-color 0.2s;
		font-size: 14px;
	}
	
	.tab:hover {
		color: var(--text-primary);
	}
	
	.tab.active {
		color: var(--accent-color);
		border-bottom-color: var(--accent-color);
	}
	
	.tab-content {
		margin-top: 24px;
	}
	
	.section-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 20px;
	}
	
	.section-header h3 {
		font-size: 18px;
		font-weight: 600;
		color: var(--text-primary);
		margin: 0;
	}
	
	.add-buttons {
		display: flex;
		gap: 8px;
		flex-wrap: wrap;
	}
	
	.add-btn {
		padding: 8px 16px;
		background-color: var(--bg-tertiary);
		border: 1px solid var(--border-color);
		border-radius: 6px;
		color: var(--text-primary);
		cursor: pointer;
		font-size: 13px;
		transition: background-color 0.2s, border-color 0.2s;
	}
	
	.add-btn:hover {
		background-color: var(--border-color);
		border-color: var(--accent-color);
	}
	
	.empty-state {
		text-align: center;
		padding: 60px 20px;
		color: var(--text-secondary);
	}
	
	.empty-state p {
		margin: 8px 0;
	}
	
	.empty-hint {
		font-size: 13px;
		color: var(--text-secondary);
	}
	
	.model-list {
		display: flex;
		flex-direction: column;
		gap: 12px;
	}
	
	.model-item {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 16px;
		background-color: var(--bg-tertiary);
		border: 1px solid var(--border-color);
		border-radius: 8px;
	}
	
	.model-info {
		flex: 1;
	}
	
	.model-name {
		font-size: 15px;
		font-weight: 500;
		color: var(--text-primary);
		margin-bottom: 4px;
	}
	
	.model-details {
		font-size: 13px;
		color: var(--text-secondary);
		margin-bottom: 8px;
	}
	
	.available-models {
		margin-top: 8px;
	}
	
	.models-label {
		font-size: 12px;
		color: var(--text-secondary);
		margin-right: 8px;
	}
	
	.models-list {
		display: flex;
		flex-wrap: wrap;
		gap: 6px;
		margin-top: 4px;
	}
	
	.model-tag {
		display: inline-block;
		padding: 4px 8px;
		background-color: var(--bg-secondary);
		border: 1px solid var(--border-color);
		border-radius: 4px;
		font-size: 11px;
		color: var(--text-primary);
		font-family: 'Courier New', monospace;
	}
	
	.model-tag.more {
		color: var(--accent-color);
		border-color: var(--accent-color);
	}
	
	.model-actions {
		display: flex;
		align-items: center;
		gap: 12px;
	}
	
	.verified-badge {
		font-size: 12px;
		color: #10b981;
	}
	
	.unverified-badge {
		font-size: 12px;
		color: #ef4444;
	}
	
	.edit-btn {
		padding: 6px 12px;
		background-color: var(--bg-secondary);
		border: 1px solid var(--border-color);
		border-radius: 6px;
		color: var(--text-primary);
		cursor: pointer;
		font-size: 13px;
		transition: background-color 0.2s, border-color 0.2s;
	}
	
	.edit-btn:hover {
		background-color: var(--border-color);
		border-color: var(--accent-color);
	}
	
	.add-modal-content {
		background-color: var(--bg-secondary);
		border-radius: 12px;
		width: 90%;
		max-width: 500px;
		box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
	}
	
	.add-modal-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 20px 24px;
		border-bottom: 1px solid var(--border-color);
	}
	
	.add-modal-header h3 {
		font-size: 18px;
		font-weight: 600;
		color: var(--text-primary);
		margin: 0;
	}
	
	.add-modal-body {
		padding: 24px;
	}
	
	.form-group {
		margin-bottom: 20px;
	}
	
	.form-group label {
		display: block;
		font-size: 14px;
		font-weight: 500;
		color: var(--text-primary);
		margin-bottom: 8px;
	}
	
	.form-group input {
		width: 100%;
		padding: 10px 12px;
		background-color: var(--bg-tertiary);
		border: 1px solid var(--border-color);
		border-radius: 6px;
		color: var(--text-primary);
		font-size: 14px;
		transition: border-color 0.2s;
	}
	
	.form-group input:focus {
		outline: none;
		border-color: var(--accent-color);
	}
	
	.form-group input::placeholder {
		color: var(--text-secondary);
	}
	
	.form-actions {
		display: flex;
		justify-content: flex-end;
		gap: 12px;
		margin-top: 24px;
	}
	
	.cancel-btn {
		padding: 10px 20px;
		background: none;
		border: 1px solid var(--border-color);
		border-radius: 6px;
		color: var(--text-primary);
		cursor: pointer;
		font-size: 14px;
		transition: background-color 0.2s, border-color 0.2s;
	}
	
	.cancel-btn:hover {
		background-color: var(--bg-tertiary);
		border-color: var(--accent-color);
	}
	
	.submit-btn {
		padding: 10px 20px;
		background-color: var(--accent-color);
		border: none;
		border-radius: 6px;
		color: white;
		cursor: pointer;
		font-size: 14px;
		font-weight: 500;
		transition: background-color 0.2s;
	}
	
	.submit-btn:hover:not(:disabled) {
		background-color: var(--accent-hover);
	}
	
	.submit-btn:disabled {
		opacity: 0.6;
		cursor: not-allowed;
	}
	
	.error-message {
		padding: 12px;
		background-color: rgba(239, 68, 68, 0.1);
		border: 1px solid rgba(239, 68, 68, 0.3);
		border-radius: 6px;
		color: #ef4444;
		font-size: 14px;
		margin-bottom: 20px;
	}
	
	.success-message {
		padding: 12px;
		background-color: rgba(16, 185, 129, 0.1);
		border: 1px solid rgba(16, 185, 129, 0.3);
		border-radius: 6px;
		color: #10b981;
		font-size: 14px;
		margin-bottom: 20px;
	}
</style>
