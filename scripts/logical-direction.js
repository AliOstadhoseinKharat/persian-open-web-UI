const PROPERTIES = new Map([
	['margin-left', 'margin-inline-start'],
	['margin-right', 'margin-inline-end'],
	['padding-left', 'padding-inline-start'],
	['padding-right', 'padding-inline-end'],
	['border-left', 'border-inline-start'],
	['border-right', 'border-inline-end'],
	['border-left-width', 'border-inline-start-width'],
	['border-right-width', 'border-inline-end-width'],
	['border-left-color', 'border-inline-start-color'],
	['border-right-color', 'border-inline-end-color'],
	['border-left-style', 'border-inline-start-style'],
	['border-right-style', 'border-inline-end-style'],
	['scroll-margin-left', 'scroll-margin-inline-start'],
	['scroll-margin-right', 'scroll-margin-inline-end'],
	['scroll-padding-left', 'scroll-padding-inline-start'],
	['scroll-padding-right', 'scroll-padding-inline-end'],
	['border-top-left-radius', 'border-start-start-radius'],
	['border-top-right-radius', 'border-start-end-radius'],
	['border-bottom-left-radius', 'border-end-start-radius'],
	['border-bottom-right-radius', 'border-end-end-radius']
]);

// Runs after Tailwind. Physical left/right become inline-start/end, so the same
// utilities follow the document direction on every page. 50% is left alone
// because it is paired with translateX(-50%) for centering.
function logicalDirection() {
	return {
		postcssPlugin: 'logical-direction',
		OnceExit(root) {
			root.walkDecls((decl) => {
				const mapped = PROPERTIES.get(decl.prop);
				if (mapped) {
					decl.prop = mapped;
					return;
				}

				if (decl.prop === 'left' || decl.prop === 'right') {
					if (decl.value.includes('50%')) return;
					decl.prop = decl.prop === 'left' ? 'inset-inline-start' : 'inset-inline-end';
					return;
				}

				if (decl.prop === 'text-align' && (decl.value === 'left' || decl.value === 'right')) {
					decl.value = decl.value === 'left' ? 'start' : 'end';
					return;
				}

				if (
					(decl.prop === 'float' || decl.prop === 'clear') &&
					(decl.value === 'left' || decl.value === 'right')
				) {
					decl.value = decl.value === 'left' ? 'inline-start' : 'inline-end';
					return;
				}

				if (decl.prop === 'transform-origin') {
					decl.value = decl.value.replace(/\bleft\b/g, 'start').replace(/\bright\b/g, 'end');
				}
			});
		}
	};
}

logicalDirection.postcss = true;

export default logicalDirection;
