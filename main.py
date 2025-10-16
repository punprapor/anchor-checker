from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Твой полный список
urls = [
    'https://ecasinos.at/casinos/stonevegas-casino/',
    'https://ecasinos.at/casinos/asino/',
    'https://ecasinos.at/casinos/bigclash-casino/',
    'https://ecasinos.at/casinos/20bet/',
    'https://ecasinos.at/casinos/bizzo/',
    'https://ecasinos.at/casinos/azurslot/',
    'https://ecasinos.at/casinos/ivybet/',
    'https://ecasinos.at/casinos/kingmaker-casino/',
    'https://ecasinos.at/casinos/weltbet/',
    'https://ecasinos.at/casinos/hell-spin/',
    'https://ecasinos.at/casinos/millioner/',
    'https://ecasinos.at/casinos/n1-casino/',
    'https://ecasinos.at/casinos/gamblezen-casino/',
    'https://ecasinos.at/casinos/rooster-bet-casino/',
    'https://ecasinos.at/casinos/kingbilly/',
    'https://ecasinos.at/casinos/gransino/',
    'https://ecasinos.at/casinos/wyns/',
    'https://ecasinos.at/casinos/divaspin/',
    'https://ecasinos.at/casinos/coolzino-casino/',
    'https://ecasinos.at/casinos/casinova-casino/',
    'https://ecasinos.at/casinos/betandyou/',
    'https://ecasinos.at/casinos/lucky-hunter/',
    'https://ecasinos.at/casinos/wazamba/',
    'https://ecasinos.at/casinos/ice/',
    'https://ecasinos.at/casinos/corgibet-casino/',
    'https://ecasinos.at/casinos/glitchspin-casino/',
    'https://ecasinos.at/casinos/22bet/',
    'https://ecasinos.at/casinos/fridayroll-casino/',
    'https://ecasinos.at/casinos/playfina/',
    'https://ecasinos.at/casinos/888starz-casino/',
    'https://ecasinos.at/casinos/bwin/',
    'https://ecasinos.at/casinos/goldex-casino/',
    'https://ecasinos.at/casinos/luckystart/',
    'https://ecasinos.at/casinos/national-casino/',
    'https://ecasinos.at/casinos/tsars/',
    'https://ecasinos.at/casinos/cyber-bet/',
    'https://ecasinos.at/casinos/betmatch-casino/',
    'https://ecasinos.at/casinos/ritzo-casino/',
    'https://ecasinos.at/casinos/chachabet/',
    'https://ecasinos.at/casinos/avocasino/',
    'https://ecasinos.at/casinos/betbeast/',
    'https://ecasinos.at/casinos/wildsino-casino/',
    'https://ecasinos.at/casinos/mobile-casinos/ipad-casinos/',
    'https://ecasinos.at/casinos/kas-casino/',
    'https://ecasinos.at/casinos/tonybet/',
    'https://ecasinos.at/casinos/slotnite/',
    'https://ecasinos.at/casinos/rich-royal/',
    'https://ecasinos.at/casinos/rx-casino/',
    'https://ecasinos.at/casinos/tikitaka/',
    'https://ecasinos.at/casinos/bookofbet-casino/',
    'https://ecasinos.at/casinos/kosmonaut/',
    'https://ecasinos.at/casinos/neon54/',
    'https://ecasinos.at/casinos/casinomega-casino/',
    'https://ecasinos.at/casinos/velobet/',
    'https://ecasinos.at/casinos/n1-bet/',
    'https://ecasinos.at/casinos/happyslots-casino/',
    'https://ecasinos.at/casinos/spinbara-casino/',
    'https://ecasinos.at/casinos/megapari-casino/',
    'https://ecasinos.at/casinos/slotspalace/',
    'https://ecasinos.at/casinos/888casino/',
    'https://ecasinos.at/casinos/spinfever/',
    'https://ecasinos.at/casinos/ohne-lizenz/',
    'https://ecasinos.at/casinos/playfortuna/',
    'https://ecasinos.at/casinos/oh-my-spins/',
    'https://ecasinos.at/casinos/ivibet/',
    'https://ecasinos.at/casinos/sol-casino/',
    'https://ecasinos.at/casinos/hot-bet/',
    'https://ecasinos.at/casinos/pirate-play/',
    'https://ecasinos.at/casinos/axe-casino/',
    'https://ecasinos.at/casinos/booi/',
    'https://ecasinos.at/casinos/oshi-casino/',
    'https://ecasinos.at/casinos/mr-pacho-casino/',
    'https://ecasinos.at/casinos/winscore/',
    'https://ecasinos.at/casinos/cobra-casino/',
    'https://ecasinos.at/casinos/joo/',
    'https://ecasinos.at/casinos/sultanbet/',
    'https://ecasinos.at/casinos/zeuswin/',
    'https://ecasinos.at/casinos/dreamplay-casino/',
    'https://ecasinos.at/casinos/oxi-casino/',
    'https://ecasinos.at/casinos/spinrise-casino/',
    'https://ecasinos.at/casinos/duospin-casino/',
    'https://ecasinos.at/casinos/wild-pharao/',
    'https://ecasinos.at/casinos/vave/',
    'https://ecasinos.at/casinos/rolldorado/',
    'https://ecasinos.at/casinos/casombie/',
    'https://ecasinos.at/casinos/casimba/',
    'https://ecasinos.at/casinos/jungliwin/',
    'https://ecasinos.at/casinos/lazybar/',
    'https://ecasinos.at/casinos/lemon/',
    'https://ecasinos.at/casinos/gslot/',
    'https://ecasinos.at/casinos/catcasino/',
    'https://ecasinos.at/casinos/spinline/',
    'https://ecasinos.at/casinos/spinsup/',
    'https://ecasinos.at/casinos/betista-casino/',
    'https://ecasinos.at/casinos/fonbet-casino/',
    'https://ecasinos.at/casinos/caspero/',
    'https://ecasinos.at/casinos/wild-fortune/',
    'https://ecasinos.at/casinos/funbet-casino/',
    'https://ecasinos.at/casinos/rioace/',
    'https://ecasinos.at/casinos/pribet/',
    'https://ecasinos.at/casinos/golden-star/',
    'https://ecasinos.at/casinos/crown-play/',
    'https://ecasinos.at/casinos/bitvegas/',
    'https://ecasinos.at/casinos/iwild-casino/',
    'https://ecasinos.at/casinos/energy-casino/',
    'https://ecasinos.at/casinos/skol/',
    'https://ecasinos.at/casinos/gioo/',
    'https://ecasinos.at/casinos/beonbet-casino/',
    'https://ecasinos.at/casinos/betsio-casino/',
    'https://ecasinos.at/casinos/avalon78/',
    'https://ecasinos.at/casinos/slota-casino/',
    'https://ecasinos.at/casinos/banzai-casino/',
    'https://ecasinos.at/casinos/woo/',
    'https://ecasinos.at/casinos/cookie-casino/',
    'https://ecasinos.at/casinos/casinoly/',
    'https://ecasinos.at/casinos/rockwin-casino/',
    'https://ecasinos.at/casinos/live/',
    'https://ecasinos.at/casinos/playbet-io/',
    'https://ecasinos.at/casinos/impressario/',
    'https://ecasinos.at/casinos/wild-robin/',
    'https://ecasinos.at/casinos/fight-club-casino/',
    'https://ecasinos.at/casinos/wildz/',
    'https://ecasinos.at/casinos/dexterbet/',
    'https://ecasinos.at/casinos/yoju/',
    'https://ecasinos.at/casinos/madcasino/',
    'https://ecasinos.at/casinos/slotum/',
    'https://ecasinos.at/casinos/winz-io/',
    'https://ecasinos.at/casinos/rolling-slots/',
    'https://ecasinos.at/casinos/dazardbet/',
    'https://ecasinos.at/casinos/ybets-casino/',
    'https://ecasinos.at/casinos/slotimo/',
    'https://ecasinos.at/casinos/amunra/',
    'https://ecasinos.at/casinos/pledoo/',
    'https://ecasinos.at/casinos/bet-it-all/',
    'https://ecasinos.at/casinos/levelup/',
    'https://ecasinos.at/casinos/gg-bet/',
    'https://ecasinos.at/casinos/vulkan-vegas/',
    'https://ecasinos.at/casinos/winbay-casino/',
    'https://ecasinos.at/casinos/casino-gods/',
    'https://ecasinos.at/casinos/plangames/'
]

results = []

options = webdriver.ChromeOptions()
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

driver = webdriver.Chrome(options=options)

for url in urls:
    print(f"\n🔍 {url}")
    try:
        driver.get(url)
        time.sleep(3)  # Ждем загрузку
        
        # Используем твой XPath для TOC
        toc_items = driver.find_elements(By.XPATH, "/html/body/div[3]/main/section[1]/div[2]/ul/li")
        
        print(f"   Элементов в TOC: {len(toc_items)}")
        
        if len(toc_items) == 0:
            # Попробуем более гибкий вариант
            toc_items = driver.find_elements(By.XPATH, "//main//section//ul/li/a[contains(@href, '#')]/..")
            print(f"   Альтернативный поиск: {len(toc_items)}")
        
        for item in toc_items:
            try:
                # Ищем ссылку внутри li
                link = item.find_element(By.TAG_NAME, 'a')
                href = link.get_attribute('href')
                text = link.text.strip()
                
                if not href or '#' not in href or not text:
                    continue
                
                anchor = href.split('#')[1]
                
                # Проверяем наличие якоря
                # 1. По ID
                exists_id = len(driver.find_elements(By.XPATH, f"//*[@id='{anchor}']")) > 0
                
                # 2. По заголовку с cs-title классом
                exists_title = len(driver.find_elements(By.XPATH, 
                    f"//h2[@id='{anchor}'] | //h3[@id='{anchor}'] | //h4[@id='{anchor}']"
                )) > 0
                
                exists = exists_id or exists_title
                
                status = "✅" if exists else "❌"
                print(f"   {status} {text[:60]}")
                
                results.append({
                    'url': url,
                    'link_text': text,
                    'anchor': anchor,
                    'full_href': href,
                    'exists': exists
                })
                
            except Exception as e:
                continue
                
    except Exception as e:
        print(f"   ⚠️ Ошибка загрузки: {e}")
        continue

driver.quit()

print(f"\n{'='*70}")
print(f"📊 ИТОГО:")
print(f"{'='*70}")

if len(results) > 0:
    df = pd.DataFrame(results)
    
    # Полный отчет
    df.to_csv('anchor_check_full.csv', index=False, encoding='utf-8-sig')
    
    # Только ошибки
    missing = df[df['exists'] == False]
    
    print(f"Проверено страниц: {df['url'].nunique()}")
    print(f"Всего якорей: {len(df)}")
    print(f"✅ Корректных: {len(df) - len(missing)}")
    print(f"❌ Битых: {len(missing)}")
    
    if len(missing) > 0:
        print(f"\n{'='*70}")
        print("❌ ПРОБЛЕМНЫЕ ЯКОРЯ:")
        print(f"{'='*70}\n")
        
        missing.to_csv('anchor_check_ERRORS.csv', index=False, encoding='utf-8-sig')
        
        # Группируем по URL
        for url_group in missing['url'].unique():
            errors = missing[missing['url'] == url_group]
            print(f"\n🔗 {url_group}")
            for _, row in errors.iterrows():
                print(f"   ❌ {row['anchor']}")
                print(f"      Текст: {row['link_text'][:80]}")
        
        print(f"\n💾 Сохранено: anchor_check_ERRORS.csv")
    else:
        print("\n✅ Все якоря на месте! Проблем не найдено.")
    
    print(f"\n💾 Полный отчет: anchor_check_full.csv")
    
else:
    print("\n⚠️ Не найдено ни одного якоря!")
    print("Проверь структуру первой страницы вручную.")