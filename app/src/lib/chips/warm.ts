import { staticUrl } from '../paths';

let warmed = false;
/** A pointer on the Chips tab: fetch the list (its own small chunk) and the first chip's layout render. */
export function warmChips(): void {
	if (warmed) return;
	warmed = true;
	import('./data').then(({ chips }) => {
		if (chips[0]) new Image().src = staticUrl(chips[0].preview);
	});
}
