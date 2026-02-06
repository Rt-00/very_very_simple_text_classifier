<script lang="ts">
	import { analyzeText, type AnalysisResponse } from '$lib/api';

	let text = '';
	let result: AnalysisResponse | null = null;
	let loading = false;
	let error: string | null = null;

	async function handleAnalyze() {
		loading = true;
		error = null;
		result = null;

		try {
			result = await analyzeText(text);
		} catch (error) {
			error = 'Erro ao analisar o texto';
		} finally {
			loading = false;
		}
	}
</script>

<div class="flex min-h-screen items-center justify-center bg-gray-100 p-4">
	<div class="w-full max-w-xl space-y-4 rounded bg-white p-6 shadow">
		<h1 class="text-xl font-semibold">AI Insight Service</h1>

		<!-- svelte-ignore element_invalid_self_closing_tag -->
		<textarea
			class="w-full rounded border p-2"
			rows="5"
			bind:value={text}
			placeholder="Digite um texto para a análise..."
		/>

		<button
			on:click={handleAnalyze}
			class="rounded bg-black px-4 py-2 text-white shadow disabled:opacity-50"
			disabled={loading || !text}
		>
			{loading ? 'Analisando...' : 'Analisar'}
		</button>

		{#if error}
			<p class="text-red-600">{error}</p>
		{/if}

		{#if result}
			<div>
				<p><strong>Resultado: </strong> {result.label}</p>
				<p><strong>Score: </strong> {result.score.toFixed(2)}</p>
			</div>
		{/if}
	</div>
</div>
