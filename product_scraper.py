from playwright.sync_api import sync_playwright
import csv
AFFILIATE_TAG = "tingostore-20"
#aff ko sperate kara
def make_affiliate_url(href):
    parts = href.split("/dp/")
    if len(parts) > 1:
        asin =parts[1].split("/")[0]
        return f"https://www.amazon.com/dp/{asin}?tag={AFFILIATE_TAG}"
    return "https://www.amazon.com"+href
def run():
    with sync_playwright() as p:
        
        browser = p.chromium.launch(headless=False)
        #agent zaroor
        context =browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
        page = context.new_page()
        page.goto("https://www.amazon.com")

        #scrape best sellers
        page.goto("https://www.amazon.com/best-sellers-kitchen/zgbs/kitchen",wait_until="domcontentloaded",timeout=60000)
        # page.wait_for_load_state("networkidle")

        page.wait_for_timeout(3000)
        #product srape
        product=[]
        items = page.locator("div.zg-grid-general-faceout").all()


        for item in items[:10]:

            title_el = item.locator("div._cDEzb_p13n-sc-css-line-clamp-3_g3dy1, span._cDEzb_p13n-sc-css-line-clamp-1_1Fn1y")
            
            link_el = item.locator("a.a-link-normal").first

            img_el = item.locator("img").first
            if title_el.count() >0:
                title_text = title_el.first.inner_text().strip()
                link_ref = link_el.get_attribute("href") if link_el.count() >0 else""
                affiliate_url = make_affiliate_url(link_ref) #clean affiliate
                #image element say url nikalo 
                img_url = img_el.get_attribute("src") if img_el.count() >0 else""
                product.append({

                    "title":title_text,
                    # "url":"https://www.amazon.com"+link_ref
                       "affiliate_url" :affiliate_url,
                       "image_url":img_url


                })
                
                # print(f"{title_text}")
                # print(f"{link_ref}\n")
                #image url scrape
                # img_url = img_el

        with open("F:/Automation/products.csv","w",newline="",encoding="utf-8") as f:
            writer =csv.DictWriter(f,fieldnames=["title","affiliate_url","image_url"])
            writer.writeheader()
            writer.writerows(product)

        browser.close()
        return product

                      
run()

