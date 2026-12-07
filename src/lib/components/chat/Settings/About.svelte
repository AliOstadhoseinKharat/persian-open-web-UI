<script lang="ts">
	// Keep keys in nested template expressions visible to i18next-parser.
	// $i18n.t("licensed under");

	import { getVersionUpdates } from '$lib/apis';
	import { getOllamaVersion } from '$lib/apis/ollama';
	import { WEBUI_BUILD_CHANNEL, WEBUI_VERSION } from '$lib/constants';
	import { WEBUI_NAME, config, settings } from '$lib/stores';
	import { compareVersion } from '$lib/utils';
	import { onMount, getContext } from 'svelte';

	import BuildVersion from '$lib/components/common/BuildVersion.svelte';
	import UserSettingRow from './UserSettingRow.svelte';
	import UserSettingSection from './UserSettingSection.svelte';

	const i18n: any = getContext('i18n');

	let ollamaVersion = '';

	let updateAvailable = null;
	let version = {
		current: '',
		latest: ''
	};
	const actionButtonClass =
		'text-xs text-base-500 transition-colors hover:text-base-900 dark:text-base-500 dark:hover:text-base-0';

	const checkForVersionUpdates = async () => {
		updateAvailable = null;
		version = await getVersionUpdates(localStorage.token).catch((error) => {
			return {
				current: WEBUI_VERSION,
				latest: null
			};
		});

		console.log(version);

		updateAvailable = compareVersion(version.latest, version.current);
		console.log(updateAvailable);
	};

	onMount(async () => {
		ollamaVersion = await getOllamaVersion(localStorage.token).catch((error) => {
			return '';
		});

		if (WEBUI_BUILD_CHANNEL === 'main' && $config?.features?.enable_version_update_check) {
			checkForVersionUpdates();
		}
	});
</script>

<div id="tab-about" class="flex flex-col h-full justify-between text-sm">
	<h2 class="text-sm font-medium text-base-900 dark:text-base-0 mb-4">
		{$i18n.t('settings.personal.about.title')}
	</h2>

	<div class="flex-1 min-h-0 overflow-y-auto scrollbar-hover pr-1.5">
		<!-- LICENSE covers this Open WebUI About identifier.
		Do not alter, remove, obscure, or replace it except as LICENSE permits:
		https://docs.openwebui.com/license. -->
		<UserSettingSection
			title={`${$WEBUI_NAME} ${$i18n.t('settings.personal.about.sections.version.title')}`}
			first
		>
			<UserSettingRow>
				<div slot="label" class="flex flex-col text-xs text-base-600 dark:text-base-400">
					<div
						class="flex flex-wrap {($settings?.highContrastMode ?? false)
							? 'items-center'
							: ''} gap-1"
					>
						<BuildVersion />

						{#if WEBUI_BUILD_CHANNEL === 'main' && $config?.features?.enable_version_update_check}
							{#if version.latest === null}
								<span>{$i18n.t('Could not check for updates')}</span>
							{:else}
								<a
									class={($settings?.highContrastMode ?? false)
										? 'inline-flex min-h-6 items-center'
										: ''}
									href="https://github.com/open-webui/open-webui/releases/tag/v{version.latest}"
									target="_blank"
								>
									{updateAvailable === null
										? $i18n.t('Checking for updates...')
										: updateAvailable
											? `(v${version.latest} ${$i18n.t('available!')})`
											: $i18n.t('(latest)')}
								</a>
							{/if}
						{/if}
					</div>
				</div>

				{#if WEBUI_BUILD_CHANNEL === 'main' && $config?.features?.enable_version_update_check}
					<button
						class={actionButtonClass}
						on:click={() => {
							checkForVersionUpdates();
						}}
					>
						{$i18n.t('settings.personal.about.checkForUpdates.label')}
					</button>
				{/if}
			</UserSettingRow>

			{#if $config?.license_metadata}
				<!-- LICENSE covers this Open WebUI license attribution.
				Do not alter, remove, obscure, or replace it except as LICENSE permits:
				https://docs.openwebui.com/license. -->
				<div class="text-xs text-base-600 dark:text-base-400">
					{#if !$WEBUI_NAME.includes('Open WebUI')}
						<span>{$WEBUI_NAME}</span> -
					{/if}
					<span class="capitalize">{$config?.license_metadata?.type}</span>
					{$i18n.t('license purchased by')}
					<span class="capitalize">{$config?.license_metadata?.organization_name}</span>
				</div>
			{/if}
		</UserSettingSection>

		{#if ollamaVersion}
			<UserSettingSection title={$i18n.t('settings.personal.about.sections.ollamaVersion.title')}>
				<div class="text-xs text-base-600 dark:text-base-400">
					{ollamaVersion ?? 'N/A'}
				</div>
			</UserSettingSection>
		{/if}

		<UserSettingSection>
			<div class="text-xs text-base-400 dark:text-base-500">
				{$i18n.t('Copyright (c)')}
				{new Date().getFullYear()}
				{$i18n.t('All rights reserved.')}
			</div>

			<div class="text-xs text-base-400 dark:text-base-500">
				{$i18n.t('Created by')}
				A.Ostadhossein
			</div>
		</UserSettingSection>
	</div>
</div>
