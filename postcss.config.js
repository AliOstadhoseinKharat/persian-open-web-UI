import tailwindcss from '@tailwindcss/postcss';
import logicalDirection from './scripts/logical-direction.js';

export default {
	plugins: [tailwindcss(), logicalDirection()]
};
