from pathlib import Path

path = Path('brain/wiki/merch_news/b2b/2026-11-25-eu-pfas-restriction-b2b.md')
text = path.read_text(encoding='utf-8')

# Add citations to the numbers in the text
old_text = '**Суть в одном предложении.** 19 ноября 2026 года SEAC ECHA принял финальное мнение по универсальному ограничению PFAS по REACH - это рекомендация Еврокомиссии, закон еще не принят. Но уже работают два обязательных режима: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related). Они кумулятивны - выполнение одного не снимает обязательства по другому.'

new_text = '**Суть в одном предложении.** 19 ноября 2026 года SEAC ECHA принял финальное мнение по универсальному ограничению PFAS по REACH - это рекомендация Еврокомиссии, закон еще не принят [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Но уже работают два обязательных режима: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related) [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Они кумулятивны - выполнение одного не снимает обязательства по другому [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/).'

text = text.replace(old_text, new_text)

# Also add citation to the >10000 PFAS number
old_context = 'Рынок фуд-упаковки (молдед файбер, бумага, картон, баггас, бамбук) сталкивается с тремя параллельными режимами PFAS-контроля. > 10 000 PFAS веществ, целевой анализ ловит только известные.'
new_context = 'Рынок фуд-упаковки (молдед файбер, бумага, картон, баггас, бамбук) сталкивается с тремя параллельными режимами PFAS-контроля. > 10 000 PFAS веществ [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/), целевой анализ ловит только известные.'
text = text.replace(old_context, new_context)

path.write_text(text, encoding='utf-8')
print('Fixed eu-pfas-restriction-b2b.md')