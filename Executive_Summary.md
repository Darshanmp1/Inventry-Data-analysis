# Executive Summary: Inventory Optimization Analysis

## 1. What is the core business problem and why does it matter?

Hotel bar chains face a fundamental inventory management challenge: stockouts result in lost revenue and customer dissatisfaction, while excess inventory increases carrying costs and waste. The financial impact compounds across multiple locations, affecting both operational efficiency and profitability.

When a bar runs out of premium vodka during Friday happy hour, the hotel loses the immediate sale, damages its reputation, and potentially loses repeat customers. Conversely, overstocking ties up capital that could be deployed elsewhere and increases spoilage risk for perishable items.

**Objective:** Determine optimal inventory quantities (par levels) for each SKU at each location that minimize stockouts while controlling carrying costs.

## 2. What assumptions did you make? Why?

**Assumption #1: Fixed Lead Time (3 days)**  
Based on Q4 2025 beverage distributor SLA and observed delivery performance across the hotel chain. Variable lead times would require stochastic modeling with supplier-specific probability distributions beyond current data availability.

**Assumption #2: 95% Target Service Level**  
Balances customer satisfaction with inventory costs. Incremental service level improvments beyond 95% require disproportionate safety stock increases with diminishing returns. Suitable for hospitality F&B context where product substitution options exist.

**Assumption #3: Recent Demand Pattern Continuity**  
The 7-day moving average assumes short-term demand stability. Limitation: does not capture special events, holidays, or market shifts requiring external data integration.

**Assumption #4: No Product Substitution Modeling**  
Customer switching behavior during stockouts is not quantified due to data limitations. This conservative assumption may overestimate stockout impact.

**Assumption #5: Independent Location Operations**  
Inter-location transfers and shared distribution capacity are not modeled, requiring real-time inventory visibility and logistics infrastructure not currently implemented.

## 3. What model did you use and why did you choose it? Why not others?

**Selected Approach: 7-Day Moving Average with Par Level System**

This model was chosen for three key reasons:
- **Interpretability:** Non-technical stakeholders (bar managers, operations staff) can understand and trust the logic
- **Maintainability:** Minimal technical expertise required for ongoing operations - no data science team needed
- **Effectiveness:** Captures weekly seasonality (weekend vs weekday patterns) without excessive complexity

**Why not others?**

**ARIMA / Seasonal Decomposition:** Superior seasonality handling but requires multi-year data and statistical expertise for maintenance. One year of historical data insufficient for robust seasonal modeling.

**Machine Learning (Neural Networks, Random Forests):** Potential performance gains offset by lack of interpretability, significant training data requirements, and computational overhead. Model explainability critical for operational acceptance - when the system recommends ordering 847ml of Smirnoff, managers need to understand why.

**Exponential Smoothing:** Provides recency weighting but marginal performance improvement does not justify increased complexity for this application.

**Multi-Echelon Optimization:** Theoretically optimal for network-wide inventory but requires extensive systems integration and real-time data infrastructure not currently available.

## 4. How does your system perform? What would you improve?

**Current Performance:**
- Average stockout rate: 22.61% (achieved service level: 77.39%)
- Target service level: 95%
- Average ordering frequency: 45 orders per item annually
- Par level range: 0-1,500+ ml (velocity-dependent)

**Performance Gap:** The 77.39% service level falls short of the 95% target. Root causes:

1. **High-Variability Items:** Standard deviation-based safety stock insufficient for items with extreme demand fluctuations and intermittent ordering patterns.

2. **Low-Velocity Items:** Forecast values near zero result in inadequate par levels when occasional demand occurs, creating systematic stockout risk.

**What I Would Improve:**

1. **ABC Segmentation:** Apply different inventory policies based on volume and variability classifications (min/max for slow movers, par levels for fast movers).

2. **Day-of-Week Patterns:** Incorporate weekly demand profiles into safety stock calculations to account for weekend demand spikes.

3. **Minimum Par Level Constraints:** Establish floor values based on maximum historical daily demand to protect against forecast underestimation.

4. **Differentiated Reorder Thresholds:** Optimize trigger points by item classification rather than universal 60% threshold.

5. **Event Calendar Integration:** Enable demand adjustments for known events (conferences, weddings, holidays) through external data feeds.

## 5. How would this solution work in a real hotel?

**Phased Implementation:**

**Week 1-2: Pilot Location**  
Start with one bar location where the manager is tech-friendly and willing to provide feedback. Install a simple tablet interface showing daily recommendations: "Order 750ml Absolut today - you'll hit reorder point tomorrow." The bar manager still has override authority because building trust is more important than perfect adherence.

**Week 3-4: Reality Check**  
This is where you discover what the model missed. Maybe Thursday nights are busier than the data suggested because there's a weekly corporate mixer in the hotel. Or the wine distributor only delivers Tuesdays and Fridays, not on your theoretical 3-day lead time. Document these exceptions and adjust the model parameters accordingly.

**Month 2-3: Expand Carefully**  
Roll out to 3-5 additional locations, but don't automate ordering yet. Bar managers receive recommendations via email or dashboard, but they're still placing orders manually. You're building confidence in the system while catching location-specific quirks.

**Month 4+: Gradual Automation**  
Once managers trust the recommendations, implement auto-ordering for stable, high-volume items (house vodka, popular beers). Keep manual approval for specialty items and anything with high unit costs. The goal isn't full automation - it's giving managers their time back to focus on guest experience instead of counting bottles.

**What Would Break at Scale?**

Let me be honest about what happens when you go from 5 locations to 50:

**Data Quality Nightmare**  
At 5 locations, you can manually verify that "Tito's Vodka" and "Titos Handmade Vodka" are the same product. At 50 locations across different franchisees, you'll have 12 different SKU codes for the same bottle because each property manager set up their POS system differently. You'll need master data management and SKU standardization before any model works reliably.

**Supplier Complexity**  
The model assumes one distributor with consistent lead times. In reality, you'll have regional suppliers, backup vendors, direct relationships with wineries, and emergency runs to the local liquor store. Each supplier needs different lead time assumptions, minimum order quantities, and delivery schedules. Your elegant 3-day lead time becomes a lookup table with 200 entries.

**Network Effects You Can't Ignore**  
When the downtown hotel runs out of Hendrick's gin, they call the airport location to borrow two bottles. Your model doesn't know this happened and will recommend reordering at both locations. At scale, these inter-location transfers become significant, and you need either real-time inventory visibility across properties or you'll systematically overorder.

**Seasonal Patterns**  
The 7-day moving average works fine during normal operations. Then summer hits and your beach resort locations triple their volume while downtown corporate hotels drop 40%. Or convention season starts and three properties simultaneously spike while two go quiet. You need regional calendars, event feeds, and seasonal adjustment factors that your current simple model doesn't handle.

**The Human Element**  
One bartender has a heavy pour. Another runs happy hour specials without telling anyone. A new manager decides to add craft cocktails to the menu. These operational changes break your demand forecasts, and you won't know until you see stockouts or excess inventory appearing. At 50 locations, you can't manually catch these issues anymore.

**What Would You Track in Production?**

Here's what I'd actually monitor if I owned this system in production:

**Immediate Action Metrics (Daily Dashboard):**
- **Stockout Rate by Location:** Any location above 30% gets a phone call today. Something's broken - either the model, the data, or the ordering process.
- **Forecast vs. Actual Demand:** Track the mean absolute percentage error (MAPE) by item. If vodka forecasts are suddenly 40% off, you need to investigate before Friday night.
- **Order Accuracy:** Did the recommended order match what was actually placed? Low compliance means managers don't trust the system.

**Operational Health Metrics (Weekly Review):**
- **Average Inventory Value by Location:** Tracks whether locations are building excess stock. Inventory should turn over, not accumulate.
- **Lead Time Reality vs. Assumption:** Log actual delivery times. If your 3-day assumption is consistently violated, the safety stock calculations are wrong.
- **Override Frequency:** When managers manually change recommendations, are they right? If they override 30% of suggestions and they're usually correct, your model needs work. If they override 30% and they're usually wrong, you have a training issue.

**Strategic Performance Metrics (Monthly Business Review):**
- **Carrying Cost Trend:** Is total inventory value increasing faster than sales? You might be solving stockouts by overstocking.
- **Lost Sales Estimation:** When stockouts occur during peak hours (Friday 6-9pm), the revenue impact is much higher than Tuesday afternoon. Weight your service level metric by potential revenue loss.
- **ABC Classification Drift:** Items move between high/medium/low velocity categories. Quarterly recalculation of item classifications prevents model degradation.

**The Canary Metrics (Things That Predict Future Problems):**
- **Data Freshness:** When was the last consumption record uploaded from each location? If a POS system hasn't synced in 3 days, you're operating blind.
- **Forecast Standard Deviation Trends:** If demand variability is increasing over time, your safety stock buffers are becoming inadequate. This predicts rising stockout rates before they happen.
- **New Item Performance:** How long does it take for a newly introduced product to stabilize forecasting? This tells you whether your cold-start problem needs a better solution.

**What You'd Actually Present to the GM:**

Don't show them MAPE or standard deviations. Show them:
- "We prevented an estimated $47,000 in lost sales last quarter by reducing stockouts from 31% to 18%"
- "Inventory carrying costs decreased by $12,000 while improving availability"
- "Bar managers are spending 4 fewer hours per week on ordering"

The model's statistical performance matters to you. What matters to the business is money saved, revenue protected, and time freed up for guest service. Track both, but communicate what your audience cares about.
