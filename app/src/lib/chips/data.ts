// Bundled with the route: a few KB, so the list and the preview paint with the prerendered HTML and need no fetch.
import raw from '../../../static/data/pic_layouts.json';
import type { Chip } from './chip';

export const chips = raw.chips as unknown as Chip[];
