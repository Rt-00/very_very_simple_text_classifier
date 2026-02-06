export interface AnalysisResponse {
	label: string;
	score: number;
}

export async function analyzeText(text: string): Promise<AnalysisResponse> {
	const res = await fetch('http://localhost:8000/analyze', {
		method: 'POST',
		headers: {
			'Content-Type': 'application/json'
		},
		body: JSON.stringify({ text })
	});

	if (!res.ok) {
		throw new Error('Failed to analyze text');
	}

	return res.json();
}
