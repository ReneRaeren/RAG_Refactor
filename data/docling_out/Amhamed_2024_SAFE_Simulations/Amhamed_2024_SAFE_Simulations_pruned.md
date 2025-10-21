[IMAGE REMOVED]

Review article

## Alternative sustainable aviation fuel and energy (SAFE)- A Review with selected simulation cases of study

Abdulkarem I. Amhamed a,1,* , Anwar Hamdan Al Assaf b,1 , Laurent M. Le Page c , Odi Fawwaz Alrebei a

- a Qatar Environment and Energy Research Institute (QEERI), Hamad Bin Khalifa University, Doha 34110, Qatar
- b Department of Aviation Sciences, Amman Arab University, Amman 11953, Jordan
- c Oxford Thermofluids Institute, Oxford University, Oxford, OX2 OES, UK

## A R T I C L E  I N F O

Keywords: Sustainable Aviation Fuel Hydrogen Energy Aircraft performance Combustion CFM56-7B

## 1. Introduction

As scientific and technological progress continues to advance at a rapid pace, the importance of energy to the day-to-day lives of people and the socioeconomic growth of every country, will only continue to grow (Noor et al., 2018; Aleman-Ramirez et al., 2020). Industrialization,

## A B S T R A C T

Renewable energy sources are gaining prominence as petroleum-based fuels deplete, necessitating alternative options. The aviation industry, facing increasing demand for both conventional and alternative fuels, is exploring blue hydrogen as a cleaner substitute for traditional jet fuels. This paper evaluates recent advancements in blue hydrogen production methods and hydrogen carriers such as ammonia, metal hydrides, formic acids, carbohydrates, and liquid-organic-hydrogen carriers (LOHC).

Developed economies are actively researching biofuels as potential alternatives to petroleum, offering reduced emissions, enhanced fuel security, and improved sustainability. The power-to-liquid (PtL) method is employed to assess  a  sustainable  alternative  fuel,  chemically  matching  regular  jet  fuel  using  water,  CO2,  and  renewable energy. The study examines various biofuels and their application in aviation, comparing the techno-economic and environmental performance of PtL fuels to fossil and biomass-derived jet fuels. To estimate combustion flue gas properties, a model using Aspen Plus is developed, simulating the performance of a CFM56 -7B turbofan engine  with  alternative  fuels.  Biodiesel,  ethanol,  n-butanol,  70%  NH3 -30%  H2,  and  CH4  are  evaluated, demonstrating comparable temperatures to conventional jet fuels. The NH3-H2 blend, while exhibiting lower thrust, limits the aircraft range due to reduced thrust compared to JET-A1 and kerosene-gasoline fuels. Ethanol shows slightly better thrust and range performance than the NH3-H2 blend but still falls short of conventional jet fuels.  Biofuel  and  n-butanol emerge as  promising replacements, demonstrating comparable thrust and range performance, with only a 15% reduction in aircraft range compared to JET-A1 fuel. The study provides valuable insights  into  the  potential  of  these  alternative  fuels,  emphasizing  the  need  to  consider  combustion  flue  gas temperatures and their impact on existing power plants.

a rising global population, globalization, increased urban growth, and a variety of other factors are the primary contributors to the rise in the demand for  natural  resources  and  energy.  One  of  our  most  difficult challenges today is sourcing affordable, and environmentally friendly energy. Developing countries have a higher demand for energy due to their  growing  socioeconomic  status  (Aleman-Ramirez  et  al.,  2020; Rathore et al., 2016; Energy Information Administration US, 2012). The

Abbreviations: alt , Alternative; ASTM, American Society for Testing and Materials; CLR, Chemical looping reforming; CLC, Chemical Looping Combustion; Conv , Conventional; CNG, Carbon Neutral Growth; CRI, Carbon Recovery International; DME, Dimethyl ether; DSA, Defense Standards Agency; EU, European Union; FT, Fischer-Tropsch; GTL, Gas-to-liquids; HEFAs, High-efficiency fuel automobiles; HPT, High-pressure turbine; IATA, International Air Transport Association; ICAO, International Civil Aviation Organization; LPT, Low-pressure turbine; LOHC, liquid-organic-hydrogen carriers; OECD, Organization for Economic Cooperation and Development; OTM, Oxygen transfer material; PtL, power-to-liquid; PEM, Polymer electrolyte membrane; PM, Particulate matter; SE-SMR, Sorption-Enhanced Steam Methane Reforming; SER, Sorption-enhanced reaction; SOEL, Solid oxide electrolyzer; TSA, Temperature swing adsorption; RWGS, Reversed water-gas shift.

* Corresponding author.

E-mail address: aamhamed@hbku.edu.qa (A.I. Amhamed).

1 Joint co-first author

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

Contents lists available at ScienceDirect

## Energy Reports

journal homepage: www.elsevier.com/locate/egyr

GLYPH&lt;0&gt;ΚGLYPH&lt;0&gt;ΚGLYPH&lt;0&gt;)GLYPH&lt;0&gt;MGLYPH&lt;0&gt;²GLYPH&lt;0&gt;ΚGLYPH&lt;0&gt;ΚGLYPH&lt;0&gt;7GLYPH&lt;0&gt;7

[IMAGE REMOVED]

[IMAGE REMOVED]

A.I. Amhamed et al.

| Symbols      | Symbols                                                                                                                                              |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| A            | Aircraft reference area                                                                                                                              |
| cp           | Heat capacity at constant pressure                                                                                                                   |
| cv           | Heat capacity at constant volume                                                                                                                     |
| cp / cv      | Heat capacity ratio                                                                                                                                  |
| Cd           | Aircraft drag coefficients                                                                                                                           |
| D            | Drag                                                                                                                                                 |
| F            | Power to thrust                                                                                                                                      |
| m            | fuel mass flow rat                                                                                                                                   |
| M            | fuel load                                                                                                                                            |
| R            | The range                                                                                                                                            |
| t max        | The maximum time                                                                                                                                     |
| V            | Aircraft velocity                                                                                                                                    |
| α alt , conv | Correlation for the range available using the alternative  fuel ( Ralt ) to the range available using the conventional  fuels ( Rconv                |
| ω alt , conv | The ratio of power produced by alternative fuel to the  power produced by conventional fuel using the same  turbofan engine and operating conditions |
| ρ            | Density                                                                                                                                              |

rise in global energy consumption was 1.0% in 2014 and 2015, significantly lower than the average increase of 1.9% over the past ten years. In 2015, the amount of energy that was consumed was 544.284 GJ. Of this total,  32.94%  was derived from petroleum, 29.2% was derived from coal, 23.85% was derived from natural gas, 4.45% was derived from nuclear-based power, and 9.7% was derived from other renewables such as hydropower, solar power, and wind-driven turbines (Dudley, 2018; Salvi and Subramanian, 2015; Lalvani et al., 2016). The transportation sector  uses  liquid  fuels  with  a  petroleum  foundation  as  a  primary component. In 2011,  air,  ground,  sea,  and  train  transportation  were responsible for 54% of the world ' s consumption of petroleum resources. Industry  was  responsible  for  18%,  commerce  and  agriculture  were responsible  for  11%,  petrochemistry  was  responsible  for  10%,  and electricity generation was responsible for 7% (Dudley, 2018; Yilmaz and Atmanli, 2017; Bharadwaz et al., 2016; Yilmaz et al., 2014).

It is anticipated that 74% of the energy derived from petroleum will be  utilized  in  the  transportation  industry  by  2020.  Additionally,  the demand for oil in the transportation industry is increasing rapidly, and this trend is anticipated to continue at a rate of 1.3% annually through to the year 2030. According to recent estimates, there are currently 1.2 billion motor vehicles on the roads across the globe, and this figure is anticipated to rise to 2 billion by the year 2035 (Salvi and Subramanian, 2015; Russ, 2019). As a result, it is essential that companies that produce oil,  keep track of and have an understanding of the number of automobiles that each country has. The nations that comprise the Organization  for  Economic  Cooperation  and  Development  (OECD)  own approximately 70 percent of the 870 million automobiles in circulation worldwide (Russ, 2019; Vergini and Groumpos, 2015; Saboori et al., 2016).

Toxic  contaminants  are  emitted  into  the  atmosphere  as  a  direct consequence of the generation and consumption of energy globally. The primary source of most of these pollutants is the combustion of fossil fuels (Russ, 2019). The growing number of automobiles in developing countries  requires  preventative  measures  to  reduce  the  amount  of pollution caused by exhaust gases (Yilmaz and Davis, 2022).

The total volume of pollutants created by motor vehicles increases at a rate proportional to the rate at which the number of motor vehicles increases. As accepted by the signatories of the Kyoto Protocol, carbon dioxide ( CO 2) substantially influences global climate change. In 2010, there was a 4.6% increase in CO 2  emissions compared to the previous year, with, petroleum-based activities being responsible for 22% of the

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

total CO 2 emissions  (Saboori  et  al.,  2016).  It  is  anticipated  that  the amount  of  energy  that  will  be  required  and  the  amount  of  carbon emissions that the transportation sector will produce will increase by 80% by 2030 (Saboori et al., 2016). The aviation sector of the transportation  industry  is  also  a  significant  part  of  the  industry  overall. Developed and emerging nations have invested heavily in the aviation industry over the past few decades. Since automobiles and aircraft run on  fossil  fuels,  the  aerospace  industry  needs  rules  that  address  the economy  and  the  environment.  A  significant  contribution  from  the aviation industry must be made toward preserving the natural world to keep up with the rising expectations of the modern age (Yilmaz and Davis, 2022; Sathiyamoorthi and Sankaranarayanan, 2017; Bajwa et al., 2018). As a result, renewable energy sources are required to power both aerial and ground vehicles. These industries have a significant demand for liquid fuels, and the most influential sustainable energy source to satisfy that demand should come from sources that are both domestic and  simple  to  produce  (Sidib ´ e  et  al.,  2010;  SINGH,  2020;  Dixit  and Rehman, 2012).

Significant  progress  has  been  made  in  using  biomass  to  produce alternative fuels for land transport (Noor et al., 2018; Rathore et al., 2016; Sidib ´ e et al., 2010; Rathore et al., 2019). Any biological materials with carbohydrates derived from agricultural practices and animal feed are considered biomass energy resources. When referring to fuels that are generated from biomass, the term "biofuels" may be used (SINGH, 2020; Dixit and Rehman, 2012; Rathore et al., 2019; Nghiem et al., 2013). Utilizing renewables such as biomass can improve air quality, reduce reliance on imported oil, and open new employment opportunities (Rathore et al., 2019). In many instances, countries that have a high potential for biomass production also have an abundance of materials that are not edible, such as vegetable oils and bio-alcohols. There are two distinct applications for biomass: 1) The utilization of unmodified biomass for the production of heat or electricity and 2) the transformation into biochemicals and thermochemical processes, such as the production of biodiesel and other types of fuels (Rao, 2013; Pachauri, 2012, 2016). Fig. 1 presents the biomass feedstocks that are utilized along with their consumption.

The amount of fossil fuels that can be extracted from the earth ' s crust is  limited.  The  adoption  of  renewable  energy  sources  is  necessary because  of  the  sudden  increase  in  the  cost  of  oil,  the  scarcity  of  resources, the emissions of greenhouse gases, concerns about the environment,  and  other  significant  factors  (Abou-Shanab  et  al.,  2011). Because of this, biomass is an essential component in producing biofuels, which, compared to petroleum-derived, have several advantages and can be used in ground- and air-based vehicles (Turner, 2010). Air travel was responsible for 2.00% of global carbon dioxide pollution in 2012, which  is  anticipated  to  rise  to  3.00%  by  2050  (Ekici  et  al.,  2020). Various approaches have been taken to reduce carbon dioxide emissions (Daggett et al., 2008). As a direct result of advancements in engine and fuel technology, the aviation industry can now make more efficient use of fuels and produce lower levels of emissions in comparison to 40 years ago. Jet fuel accounts for a sizeable portion of the use of fossil-based fuels. There is anticipated to be a roughly 38% increase in the demand for aviation fuel by 2015 (Hu et al., 2022a). Commercial aircraft must allocate  a  sizeable  portion  of  their  budget  to  purchase  aviation  fuel. Despite this, the airline industry is now 70 percent more fuel efficient than 40 years ago (Kallio et al., 2014; ARSEN, 2016; Kumar et al., 2018). This improvement can be attributed to several factors, such as lighter, more  aerodynamically  efficient  aircraft,  high  thermal  efficiency  gas turbines, and significant advancements in air traffic control systems.

The fuels utilized in the aviation industry must have excellent flow properties, a high energizing potential, and thermal stability. Sources of energy that meet these criteria should not pose a risk to the capacity of the  ecosystem  to  produce  food,  nor  should  they  be  responsible  for environmental damage or deforestation (Dodson et al.; Hileman et al., 2008a). Many businesses believe that the price of aviation fuels will fall to a more reasonable level soon. Additionally, alternative aviation fuels

A.I. Amhamed et al.

Fig. 1. Biomass usage and feedstock.

[IMAGE REMOVED]

should  produce  a  negligible  amount  of  carbon  emissions  throughout their  entire  lifetimes.  Feedstocks  for  some  alternative  fuels  include, Jatropha, Camelina, algae, sewage wastes, municipal, halophytes, forest leftovers, and other non-edible oil crops were used in several trials to produce aviation fuel (Hamelinck et al., 2013; Hammel, 2015, 2013). The  production  of  these  biofuels  involve  the  utilization  of  both biochemical  and  thermochemical  processes.  After  several  test  flights using biofuels were conducted after 2008, ASTM criteria were finally met in 2011 to make it possible for aircraft and engine developers to utilize biofuels (Hileman et al., 2008a). There will be a 6% utilization of 2nd-generation  biofuels  in  the  aerospace  industry,  as  forecasted  by Boeing (Abdullah et al., 2016; Ng et al., 2021). Furthermore, the International Air Transport Association (IATA) anticipates that jet fuel will contain thirty percent (30%) of biofuel by the year 2030 (Ng et al., 2021; Zhang et al., 2020a). If this goal is accomplished, the use of biofuels will have a sizeable and positive impact on developing countries ' economies and environments. Producing fuel from a wide variety of source materials that are not difficult to obtain improves the fuel ' s overall quality. Because of this, there will be a wider variety of alternative fuels available for use all over the world. As a result, there is the potential for the growth of biofuels that can be maintained on multiple fronts, including economically, environmentally, and socially (Collier et al., 2017).

In the years to come, alternative fuels will benefit national energy policies,  regardless  of  whether  they  are  used  in  ground  or  air  transportation  (Wise  et  al.,  2017).  Aviation  and  ground  vehicle  manufacturers significantly emphasize developing engines and vehicles capable of operating on alternative fuels (Johnson et al., 2022; Lin et al., 2017; Lobo et al., 2012). More research must be done to determine whether or not alternative fuels are compatible with ground vehicles, which typically operate on liquified fuel. In this context, it is crucial to consider the possibility of employing fuels with comparable qualities in gas turbines and  internal  combustion  engines  that  use  innovative  fuel  injection methods and designs.

Alcohol-derived  alternative  fuels  are  sometimes  used  in  gasoline vehicles ' internal  combustion  engines.  Over  time,  comparisons  have been made between alcohols, biodiesel, and synthetic fuels about the amount of energy they contain and their properties in engines. These fuels are used in diesel-based power plants, which are utilized significantly more frequently than gasoline-based power plants in the transport industry. Air travel and aviation have developed into significant components of the transportation system with the economic growth of nations. This sector requires a particular fuel with intermediate characteristics  between  gasoline-based  and  diesel-based  fuels.  Because  of this, the aviation industry has been forced to search for alternative fuels, leading to economic growth and the discovery of new places to get raw materials for fuel. In the same vein as the transportation industry, the aviation industry requires fuels that have been subjected to extensive testing  spanning  a  considerable  amount  of  time  and  are  reliable regarding their effects on the environment and how well they perform. When investigating bio-based aerospace fuel and bio-based road fuel, it is  necessary  to  take  into  account  the  quickly  available  and  easily accessible raw supplies (renewable hydro-carbon fuel, such as bio-based oils  and  bio-alcohols), which have the potential to be utilized in the ground transportation sector as well as the aviation sector.

A substantial effort must be placed on the production of hydrogen with a low carbon footprint if carbon neutrality in industrial regions is to be attained in the very near future. The generation of blue hydrogen requires the simultaneous production of hydrogen as well as the capture of  carbon.  Even  with  the  collection  of  CO2  emissions,  electrolysis  of water for the creation of hydrogen is a more cost-effective method than acquiring green energy. Blue hydrogen is a stopgap measure that may be used until a more permanent solution can be found to produce green hydrogen from natural sources. Because of its better scalability, blue hydrogen may make it easier to attain carbon neutrality and move more quickly toward green hydrogen. These two goals can be accomplished simultaneously.

Hydrogen  storage  can  be  achieved  through  various  methods, including  absorption  into  specific  compounds  and  manipulation  of temperature  and  pressure  parameters.  Chemical  storage  and  physisorption are both feasible alternatives for the extended preservation of hydrogen in diverse materials. There exist various methods and settings for the storage of hydrogen. Hydrogen can be generated for utilization in chemical  storage  systems  via a sequence  of  chemical  reactions. Ammonia (NH3), metal hydrides, formic acid, polysaccharides, synthetic hydrocarbons, and liquid organic hydrogen carriers (LOHC) are among the substances that have been identified as potential hydrogen storage materials.

Therefore, this paper evaluates the latest efforts in advancing the production methods of blue hydrogen. Furthermore, this paper highlights  the  lates  efforts  in  developing  hydrogen  carriers  to  enhance hydrogen storage (i.e., ammonia, metal hydrides, formic acids, carbohydrate and liquid-organic-hydrogen carriers (LOHC). This study also analyzes the characteristics of a variety of alternative energy sources. It discusses  how  these  sources  can  be  used  for  ground  and  air  transportation. In addition, the power-to-liquid (PtL) method creates a sustainable alternative fuel that chemically matches regular jet fuel using water, CO2, and renewable energy. The current status of main PtL fuel production methods is examined, along with the fuel ' s techno-economic and  environmental  performance  as  compared  to  fossil  and  biomassderived jet fuel. Finally, based on the conducted literature review, an

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

Aspen  plus  model  has  been  developed  to  estimate  the  fundamental properties of the combustion flue gases (namely, temperature, heat capacities ( cp and cv ), heat capacity ratio ( cp / cv )). In addition, the model has been developed to simulate the performance (thrust, power and the corresponding  aircraft  range)  of  a  CFM56 -7B  turbofan  engine  using alternative fuels. The JET-A1 and Kerosene (30%)-gasoline jet fuels have been used in this study as baseline fuels to benchmark the performance of the other selected alternative fuels (CH4, NH3(70%)-H2(30%), biofuel (from vegetable source), n-butanol and ethanol).

## 2. Blue hydrogen

This section elaborates on chemical looping reforming and sorptionenhanced  reforming  as  two  unique  approaches  for  enhancing  blue hydrogen generation. Both of these technologies are described in further detail  below.  The  purpose  of  this  study  is  to  improve  knowledge  of future  research  on  these  subjects  by  analyzing  previous  field  investigations. This research analyzes the obstacles involved with extending  the  benefits  of  certain  principles  to  a  varied  range  of reforming  procedures.  If  successful,  the  findings  of  this  study  might result in improved and more efficient ways for the creation of hydrogen.

## 2.1. Intensified reforming

In  response  to  the  desire  for  enhanced  hydrogen  production methods, advanced reforming techniques have been created to manufacture hydrogen in a cost-effective and ecologically friendly way. These techniques  have  been  produced  via  the  use  of  advanced  reforming techniques. In contrast to partial oxidation, chemical looping reforming (CLR)  of  a  wide  variety  of  fuels  has  been  the  subject  of  substantial research (Amhamed et al., 2022a; Karimi et al., 2014; Jiang et al., 2016; Kale  et  al.,  2013;  Wang  et  al.,  2016b).  Academic:  Researchers  have looked at the Sorption-Enhanced Steam Methane Reforming (SE-SMR) approach as a potential way of combining the removal of CO2 with the reforming process.

## 2.2. Chemical-Looping CH4  Reforming

The synthesis of syngas, which consists of hydrogen (H2) and carbon monoxide (CO), may now be accomplished by the innovative technique known as Chemical Looping Reforming (CLR). In a manner similar to that of Chemical Looping Combustion (CLC), the fuel is sent through the oxidation  process  by  use  of  a  solid  oxygen  transfer  material  (OTM) rather than by coming into direct contact with air (Alrebei et al., 2023; McGlashan,  2010;  Fan  et  al.,  2012).  As  can  be  seen  in  Fig.  2,  the

Fig. 2. Chemical-Looping of CH4 Reforming.

[IMAGE REMOVED]

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

chemical looping reforming system is made up of two fluidized bed reactors. These reactors are designated as the oxidizing reactor and the reforming  reactor,  respectively.  The  two  reactors  are  linked  to  one another, which makes it easier to move materials between them. The first reactor is responsible for the reduction of metal oxide (OTM), which is accomplished via the use of fuel; the succeeding reactor, on the other hand, is responsible for the reoxidation of OTM through the utilization of air. In CLR, OTMs are expected to create syngas, but in CLC, a full combustion  of  the  fuel  to  produce  CO2 and  H2O  is  required.  The reforming  reactor  maintains  a  high  CH4/OTM  ratio  in  order  to encourage partial oxidation of the fuel. This partial oxidation of the fuel leads to the generation of mostly CO/ H2 (Eq. 1) and a small quantity of CO2 and H2O (Eq. 2) from the fuel. In the oxidation reactor, the air is employed to reoxidize the reduced OTM in accordance with Eq. 3, and then the reoxidized OTM is returned to the reformer. In order to avoid the fuel from coming into contact with air, oxygen is delivered to it directly. It has been suggested that increasing the amount of reformation that takes place in the fuel plant as a result of the incorporation of CO2 or steam  would  lead  to  an  improvement  in  the  effectiveness  of  the  H2 production process. When reforming through an endothermic process, it is better to have low amounts of H2O/C or CO2/C owing to the increased heat needs of these ratios. Earlier research (reference (Yilmaz and Davis, 2022)) lends credence to this assertion.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

It is beneficial to convert CH4 to syngas using this approach that does not involve combustion. Depending on the particular metal oxide that is used, it may be possible to accomplish the endothermic reduction of the OTM by means of the exothermic reoxidation of the metal. This technique, which functions in a manner similar to that of an autothermal system, lessens the CO2 emissions that result from the direct burning of fuel to produce heat.

In a manner similar to chemical looping combustion, the kinetics and thermodynamics  of  the  reaction  must  be  taken  into  account  while designing a chemical looping reactor for the generation of hydrogen or syngas.  Particle  wear,  reactor  hydrodynamics,  gas  confinement,  and particulate management are some of the factors that contribute to the problem. Take into consideration how the oxygen carrier and the fuel gas interact with one another. A recirculating fluidized bed reactor is often  used  throughout  the  manufacturing  process  of  prototype  plant units (Hamdan Al Assaf et al., 2022a; Alrebei et al., 2022a). Circulating fluidized beds are often used in the burning of solid fuels and in chemical processes that include the use of solid catalysts because of their capacity to  effectively  handle  gases  and  solids,  transfer  heat  in  an  efficient manner, speed up reactions, and maintain continuous operation. It is troublesome  to  use  fluidized  reformers  for  the  generation  of  syngas owing to the large CO2 emissions that are produced, which reduces the usefulness of the gas. The fluidized bed ' s gas mixing presents a problem when it comes to managing the amount of oxygen carrier that is reduced and the quality of the syngas produced.

The design of the oxidation reactor needs to take into consideration the same considerations as the design of the reformer. In the exothermic reaction of reduced metal oxide with air, it is vital to ensure that heat is distributed uniformly across the bed in order to avoid particle fusion and a  loss  in  operational  capacity.  Industrial  designs  are  dependent  on research that has been carried out on CFB combustion systems since fluidized bed is the superior option (Charitos et al., 2011; Symonds et al., 2009; Alrebei et al., 2022a; Liu et al., 2021; Lyngfelt and Leckner, 2015). It is essential to reduce the amount of extra air in the oxidation reactor in order to keep the reforming reactor operating at its peak efficiency. This helps to ensure that the oxygen transport membrane (OTM) does not experience  a  large  acceleration  loss.  It  is  possible  to  overcome  the

A.I. Amhamed et al.

problem of carbon buildup by moving things back and forth between two different furnaces. The newly created carbon is then transported to the  oxidation  reactor,  where  it  participates  in  a  reaction  with  the reduced  OTM  that  results  in  the  production  of  heat  energy.  The reforming reactor may get some of its power from the heat. As a result of the  burning  and  displacement  of  carbon  particles  in  the  oxidation furnace, the CLR technique is inappropriate for use in the production of syngas that can capture CO2. The burning of carbon may decrease the quantity of nitrogen dioxide that is released from the oxidation tank, which  may  result  in  a  decrease  in  the  effectiveness  of  CO2  capture (Alrebei  et  al.,  2022b).  Large-scale  chemical  looping  pilot  plants generally make use of a rotating fluidized bed reactor with two connections  and  carry  out  their  processes  at  atmospheric  pressures.  It ' s possible that raising the size of the CLR unit process with the use of established technologies like circulating fluidized beds, which are used in industrial processes like FCC and CLC trials, would be beneficial.

## 2.3. Sorption-enhanced SMR

The SE-SMR method makes it possible to quickly convert natural gas into  blue  hydrogen  that  has  a  high  level  of  purity.  Through  the employment of a solid sorbent and the application of increased temperatures, the SE-SMR process combines the processes of water gas shift and reforming inside a single reactor. During the reforming and WGS operations, the stability limitations for CO2 are exceeded. This results in an increase in the efficiency of the reactant conversion. According to Le Chatelier ' s principle, the concentration of hydrogen may be raised by moving the equilibrium of the reaction toward the product side in a single step. This can be done in order to increase the amount of hydrogen present. The ability to perform a reaction and a separation at the same time may improve the overall efficiency of a process and remove the need for any extra processes.

In high-temperature applications such as SE-SMR, it is usual practice to use CO2 sorbents that are based on CaO. The fact that they are userfriendly, inexpensive, have a high sorption capacity, and rapidly carbonate is what contributes to  their  widespread  use  (Fawwaz Alrebei et al., 2022a). There are substantial benefits to be gained by including a CaO-based  sorbent  in  the  reformer.  In  order  to  create  heat  for  the endothermic reforming reaction (Eq. 5), which would otherwise need direct fuel burning, the exothermic carbonation process of the sorbent (Eq.  4)  may  accomplish  so.  By  enhancing  the  reaction  process,  it  is possible  to  use  temperatures  between  600  and  700  degrees  Celsius lower, so alleviating issues about concerns over raised energy needs and inadequate energy integration within the plant environment.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

In order for the dynamic CO2  saturation process in the sorbent to continue, renewal is required. Because calcination is an endothermic process that takes place at high temperatures and requires a lot of energy, it makes regeneration more difficult. CaCO3 has the potential to break down into a pure CO2  stream at temperatures higher than 800 degrees Celsius and in the presence of an appropriate sweep gas such as carbon dioxide or steam. This CO2 stream may then be used for storage or for other purposes. For use in high-temperature applications (over 600 degrees Celsius), such as steam methane reforming, sodium and lithium  silicates,  or  zirconates,  in  addition  to  calcium  oxide,  are appropriate choices.

The process of sorption-enhanced steam reforming has been studied in connection to a wide variety of feed types. These feed types include methane, propane, oxygenated hydrocarbons (such as ethanol, glycerol, n-butanol, and methanol), ethylene glycol, pyrolysis oils, and biogas. On each of these topics, a significant amount of study (Lysikov et al., 2008; Fawwaz Alrebei et al., 2022a; Alrebei, 2019a; Chen et al., 2011; Wang and  Rodrigues,  2005;  Anderson  et  al.,  2014;  Fawwaz  Alrebei  et  al.,

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

2019a; Lima da Silva and Müller, 2011; Iruretagoyena et al., 2018; Wang et al., 2011; Zin et al., 2012; García et al., 2021) has been carried out. Regardless of the kind of fuel being used or the operating circumstances, carbonation  will  have  an  effect  on  the  equilibrium  of  the  steam reforming and water-gas shift processes. According to the findings of research on equilibrium ratios, lowering the ideal reformer temperature (which ranges from 550 to 700 degrees Celsius) in comparison to SMR might increase both the percentage and production of hydrogen. Even when biogas is employed as a fuel source, there is a possibility that sufficient sorbent will be available to remove excess CO2 from the input stream.  By  trapping  both  the  entering  gas  and  the  exiting  CO2, sorption-enhanced reforming makes it possible to produce hydrogen in a way that is favorable to the environment. Despite the presence of CO2 in the material, the results of the tests show that steam reforming is preferable  to  dry  reforming.  This  conclusion  was  reached  based  on  the findings of the tests. When opposed to SMR, the unfavorable effect that pressure has on the SER process is comparatively less severe (Capa et al., 2020).  At  temperatures  lower  than  650  degrees  Celsius,  enhanced sorption may result in the generation of hydrogen with a purity greater than 95%. During the steam reforming process, the technique permits the  separation  of  a  CO2 stream  for  storage,  which  results  in  an improvement in energy efficiency of 20%. Because of the differences in the working conditions required for reforming and regeneration, it is advised to use separate reactors for each operation. Continuous production of hydrogen is possible, provided that the sorbent is regularly refreshed. The extension of the SE-SMR system for commercial reasons will be considerably impacted as a result of this. There have been many different configurations of the reactor suggested.

By using a motion in both directions, the dual fluidized or moving bed reactor apparatus, often known as "moving bed reactor," makes it possible to move particles more easily between two reactors. It has been suggested that the modes of operation for groups of packed bed reactors may switch back and forth between renewing and regeneration. It is necessary to take into account both the benefits and the drawbacks of any strategy.

Fluidized  bed  reactors  provide  a  number  of  benefits,  including  a reduction  in  the  size  of  the  reactor  tank,  greater  heat  control,  and increased gas-solid interaction. In the context of sorbent regeneration, where a dependable energy supply is necessary to maintain the very energy-intensive calcination operation, the aforementioned benefits are especially  favorable.  This  is  because  of  the  setting  in  which  sorbent regeneration takes place. The process known as carbonate looping is used in SE-SMR ' s fluidized bed reactors. Alternating between conditions that promote reformation and regeneration in multiple packed bed reactors allows for more efficient creation of high-pressure hydrogen. This results in a smaller tank being required to store the hydrogen produced. Both of these hypotheses need to be investigated further, especially with respect  to  the  difficult  problem  of  calculating  the  amount  of  energy needed for the calcination of sorbents. In order to address a wide range of concerns, it is required to conduct an exhaustive investigation of the construction and operation of reactors. Previous research (Diglio et al., 2017; Chisalita and Cormos, 2019) has shown that using SE-SMR technology may speed up the procedure. This finding supports the hypothesis that the acceleration is due to the technology. Diglio et al. (2019) examined the viability of SE-SMR by using a network of eight packed bed reactors in their study. The reactor network was responsible for around seventy percent of the total capital expenditure and had a substantial influence on the process ' s capital expenditures. In the comparison, the performance of the sorption-enhanced system was superior to that of the regular SMR with CO2  collection. When compared to the traditional situation, the cost of manufacturing H2 was reduced by 33%, while the cost of avoiding the production of CO2 was reduced by 40%. Inadequate  knowledge  about  planning  and  operations  may  lead  to unpredictability in cost forecasts for large-scale CO2 collection, and this is  especially  true in circumstances that include the use of innovative technology. This was uncovered in the past through a research project

A.I. Amhamed et al.

(see reference (Zhang et al., 2020a)). Rubin et al. (2010) suggested a standard costing technique that takes into account a process uncertainty factor. As a consequence, there is the possibility of an increase in capital expenditure that ranges from thirty percent to seventy percent. Because the idea of sorption-enhanced reaction (SER) is still at a low technology readiness level (TRL 5), essential information on the durability and costs of materials, reactor design, and operating variables such as temperature and pressure are still unknown. It is challenging to get at a definitive answer about the economic viability  and technological  possibility  of manufacturing hydrogen using the sorption-enhanced approach.

## 2.4. Carbon dioxide-sorbent materials for HT applications

Previous investigations (Aalrebei et al., 2022a; Wu and Wang, 2010; Broda et al., 2013) suggest that a CO2 sorbent has the potential to shift the reaction balance in favor of products inside a reformer that is used for  CO2 collection  and  fuel  reformation.  Thermodynamically  constrained processes, such as the water-gas shift and Carbonate Looping, which absorbs post-combustion CO2, have been investigated for their potential to remove CO2  from the atmosphere in situ. (Versions cited: 44 -50) The objective of these studies is to create innovative materials that are capable of selectively capturing CO2  in the course of chemical processes. The temperature at which a substance can function effectively is used to classify its various types. Materials that are based on solid amine, carbon, silica, and zeolite are regarded to have a low temperature (below 200 ℃ ), while materials that are based on LDH and MgO are considered to have an intermediate temperature (between 200 and 450 ℃ ).  The third category consists of sorbents that are effective at high temperatures (between 450 and 700 degrees Celsius). In the process of sorption-enhanced reforming, calcium, and alkaline metal compounds have been shown to be excellent high-temperature sorbents.

## 3. Hydrogen carriers

Hydrogen  storage  can  be  achieved  through  various  methods, including  absorption  into  specific  compounds  and  manipulation  of temperature  and  pressure  parameters.  Chemical  storage  and  physisorption are both feasible alternatives for the extended preservation of hydrogen in diverse materials. There exist various methods and settings for the storage of hydrogen. Hydrogen can be generated for utilization in chemical  storage  systems  via  a sequence  of  chemical  reactions. Ammonia (NH3), metal hydrides, formic acid, polysaccharides, synthetic hydrocarbons, and liquid organic hydrogen carriers (LOHC) are among the substances that have been identified as potential hydrogen storage materials.

Under  standard  conditions  of  temperature  and  pressure,  the  substance retains its liquid phase when combined with water. The storage of substantial amounts of liquid hydrogen can be achieved with minimal refrigeration, as evidenced by sources (Klerke et al., 2008; Eggmann and Othmer, 2001; Thomas and Parks, 2006). According to a study, a safe method  of  producing  hydrogen  involves  combining  ammonia  with different types of fuels and subsequently igniting the resulting mixture (Feibelman, 2005). Ammonia is considered to be a superior fuel and alcohol alternative due to its lack of carbon dioxide emissions during the manufacturing  process.  Metal  ammine  complexes  represent  a  subsequent  stage  in  the  advancement  of  the  safety  protocol  for  ammonia storage (Zhou, 2005). The utilization of DFT simulations in the context of metal ammine complexes yielded results that were highly consistent with experimental findings, as evidenced by prior research (Sakintuna et al., 2007). The aforementioned formulas are highly advantageous in forecasting the stability of recently identified metal ammine compounds and in their synthesis. Under standard atmospheric conditions of temperature and pressure, ammonia is considered a toxic gas. The production of hydrogen gas, which constitutes the residual output subsequent to the decomposition of ammonia, is a highly expensive procedure.

Hydrogen  can  be  stored  in  metal  hydrides  (Schulz  et  al.,  1999;

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

Iniguez and Yildirim, 2004) and released at room temperature or by heating the vessel. Metal hydrides can preserve up to seven percent of their  weight  as  hydrogen  when  subjected  to  temperatures  exceeding 2500 degrees Celsius (Orimo and Fujii, 2001). The hydrogen desorption properties of metal hydrides necessitate the attainment of temperatures between 120 and 200 degrees Celsius for the liberation of hydrogen content from the metal hydrides. Hydrides are considered a dependable option for hydrogen storage due to their minimal reactivity. The United States Department of Energy had set a gravimetric objective of 9 wt% for certain chemical compounds, including NaAlH4, AlH3, LiBH4, Mg(BH4) 2,  ammonia  borane  (NH3BH3),  amide/imide  systems,  Li2NH,  Li3NH, LiAlH4, Mg H2, and NaBH4. These compounds have been successful in achieving the aforementioned objective. The introduction of transition metal titanium (Ti) into sodium alanate (NaAlH4) results in a modification of the surface ion configuration, whereby Ti replaces the Na ion that was previously present. This modification facilitates the attraction of  multiple  hydrogen  ions  toward  the  designated  target  (Sato  et  al., 2003).

Mg 2 NiH 4 exhibits a notable hydrogen  storage  capacity, costeffectiveness,  lightweight  nature,  low  toxicity,  and  distinctive  structural  and  connectivity  attributes  (Broom  et  al.,  1999;  Joubert  et  al., 2006, 2002a). This characteristic renders it a compelling contender for hydrogen storage. Empirical investigations (Joubert et al., 2002b, 1999; Zaluska et al., 1999; Barkhordarian et al., 2004) have demonstrated that LaNi5 exhibits hydrogen storage capabilities, with a maximum capacity of approximately 2% of its weight. This ability was fortuitously uncovered. The Chrysler Group presented a vehicle propelled by a Millennium Cell motor utilizing granulated sodium borohydride (NaBH4). As per the data furnished by the corporation, solid-state hydrogen can serve as a precursor for the production of sodium borohydride. The chemical reaction involving sodium borohydride leads to the liberation of hydrogen gas and the consequent reconversion of the solution into borax. The utilization of liquid sodium borohydride in fuel cells serves as a direct response mechanism, thereby enabling the production of fuel cells that exhibit  superior  performance,  are  economically  viable,  and  do  not necessitate the incorporation of platinum catalysts. Certain hydrides are known to offer enhanced safety levels due to their high hydrogen storage density, which exceeds 10% by weight, and low reactivity. Boron and lithium hydrides exhibit equivalent energy per molecule. Borane has the potential to maintain its liquid state for prolonged durations upon being amalgamated with water, sodium, and ammonia. A significant amount of hydride addition is necessary to achieve the desired level of hydrogen density.  Hydrides  pose  several  challenges  due  to  their  tendency  to absorb impurities from hydrogen storage, their susceptibility to react with humid air, the complexities involved in their handling and recovery, and their potential to cause skin and eye irritation. The presence of pollutants within the hydrogen pores of the metal results in a reduction of the tank ' s lifespan, thereby diminishing its efficacy. The restricted application of aminoboranes in hydrogen storage could be attributed to their  harmful  nature,  inclination  to  initiate  multiple  polymerization reactions  and  generation  of  unwanted  intermediates.  Furthermore,  it has been demonstrated that aminoboranes exhibit this proclivity. Borohydrides  exhibit  certain  limitations,  such  as  elevated  temperatures required for dehydrogenation, non-reversible dehydrogenation, sluggish rates of both hydrogenation and dehydrogenation and the production of diborane during the dehydrogenation process. Magnesium dihydrogen monoxide (MgH2) is considered an unappealing choice due to its inadequate  hydrogen  release  rate,  susceptibility  to  air  and  oxygen,  and requirement of elevated temperatures for hydrogen release (Grasemann and Laurenczy, 2012; Joo, 2008). Chemical fuels can be utilized for the transportation of hydrogen. However, for the optimal functioning of fuel cells,  it  is  imperative  to  replace  hydrides  with  a  miniature  hydrogen generator. The aforementioned improvements led to a noteworthy rise in the expenses associated with the vehicles.

Formic acid is considered the most basic member of the carboxylic acid  family.  Methanoic  acid  is  a  plausible  nomenclature  for  the

A.I. Amhamed et al.

compound in question. Melittin is a crucial constituent in the synthesis of various chemicals and is commonly present in the venom of bees and ants. The absence of carbon monoxide in the hydrogen produced has led researchers  to  investigate  the  feasibility  of  utilizing  formic  acid  as  a means of hydrogen storage (Fellay et al., 2008; Zhang et al., 2007). Selective oxidation of HCOOH to yield H2 and CO2 can be achieved by utilizing water-soluble ruthenium catalysts, as reported in reference (Ye et al., 2009) (Fig. 3). The optimal method for hydrogen storage involves subjecting  it  to  a  pressure  range  of  100 -600  bars,  which  confers enhanced stability to the hydrogen, prolongs the lifespan of the catalyst, and eliminates the presence of CO. The process of decomposition results in the production of carbon dioxide. The reconversion of the substance into formic acid is a feasible process, which can subsequently facilitate its  utilization  in  the  generation  of  hydrogen,  following  appropriate conversion procedures. At standard temperature and pressure, formic acid exhibits a density of 4.3% and a hydrogen content of 53 g L-1.

Carbohydrates,  which  are  also  referred  to  as  polymeric  C6H10O8, represent a highly abundant and renewable bioresource. Hydrogen can be stored in solid particles or in a liquid state, with the latter necessitating  a  reduced  pressure  to  accommodate  a  substantial  amount  of hydrogen. As per recent studies (references (Zhang and Percival, 2009); Teichmann et al., 2011), it has been observed that the interplay between plant matter and water can lead to the generation of approximately 12 hydrogen atoms for every glucose unit. Carbohydrates possess the potential to serve as efficient hydrogen carriers due to their ability to be converted into hydrogen with a conversion efficiency of 100% under mild conditions. Consequently, the resulting energy density is 14.8 wt percent (Chattaraj et al., 2011).

The aforementioned molecules are classified as highly unsaturated organic  compounds  and  possess  the  ability  to  store  a  considerable quantity of hydrogen, with an average storage capacity of approximately 6% relative to their overall mass. It has been observed that an increase in energy can take place during the process of either hydrogenation or dehydrogenation of Liquid Organic Hydrogen Carriers (LOHCs) like Nethyl carbazole (Zhevago and Glebov, 2007).

## 4. Possible biofuel sources

Renewable energy sources that are clean, good for the environment, and efficient are biofuels derived from biomass. Biofuels can be utilized as  liquids,  gases,  and  solids.  Using  liquified  bio-based  fuels,  such  as vegetable oils, bio-based diesel, biomass, and bioalcohols, can potentially  supplant  liquid  fossil-based  fuels.  The  indispensable  part  that biomass plays in the transition away from fossil fuels will have consequences  for  the  financial  system,  the  climate,  and  the  possibility  of reducing  greenhouse  gas  emissions  (Johnson  et  al.,  2022).  Several

Fig. 3. Selective oxidation of HCOOH to yield H2  and CO2.

[IMAGE REMOVED]

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

nations, both industrialized and developing, are reducing their reliance on fossil fuels, cutting their emissions of greenhouse gases, and boosting rural economic growth by employing a variety of methods for the production of biofuels. Both primary and secondary fuels are created by applying distinctive production processes. Organic primary biofuels can be used immediately for a variety of purposes, including the production of electricity and heat, as well as for cooking. Examples include used cooking oils, animal fats, and timber (see also (Rathore et al., 2016); Sidib ´ e et al., 2010). It is common practice to use secondary types of biofuel to enhance the qualities of types of biofuel. Bio-based diesel, Vegetable oils, methanol, and ethanol are all types of secondary biofuels that can be used. Biogas is another example. The chemical processes used to generate secondary (or supplementary) biofuels from renewable sources are categorized into three generations, referred to as first, second, and third generation (Rathore et al., 2019). The production process of biofuels is illustrated in Fig. 4, which can be found below.

It is possible to use secondary biofuels in internal combustion engines alone or combined with fossil fuels. Internal combustion engines can  use  a  mixture  of  10%  bioethanol  and  fuels  based  on  petroleum without requiring any modifications to the engine itself. Alterations to the engine can raise the percentage of bioethanol in the blend. E85 is ethanol with a concentration of 85%, and flexible fuel vehicles are very popular in Brazil and the United States, respectively.

To continue reducing pollutants from fossil-based fuels and increasing their proportion, resources from the second and third generations of alternative fuels are now being utilized (SINGH, 2020; Dixit and Rehman, 2012). These investigations reveal that various oils are widely utilized, depending on the country of origin where the study was conducted,  including  canola,  soybean,  cotton,  palm,  and  coconut (Abou-Shanab et al., 2011). Several oils mentioned here are classified as edible and used in the food industry. Yet, waste oils and animal fats are crucial elements in biodiesel production (Lalvani et al., 2016; Yilmaz et al., 2014). Research has shown that a portion of biodiesel, specifically twenty percent, can be safely combined with diesel and utilized in internal combustion-based engines. In the foreseeable future, there will also be a significant role for replacement fuels from the 3rd generation, such as synthesis-based fuels and fuels derived from algae. One of the primary motivations for both the United States and Europe to utilize biofuels is reducing CO and CO 2  pollutants. The European Union (EU) has set a goal to increase its use of biofuels by 10% by 2020. These fuels are supported for use in the production of biofuels (Wang et al., 2016a; Wu et al., 2017; Onasch et al., 2009) because they are formed of materials that are not edible and do not have an impact on the food chain. The production of biofuels, which takes place from biomass of low edible quality, contributes to the economy ' s expansion. Recent research utilizing non-edible sources such as jatropha, algae, Camelina, and other wastes demonstrated significant promise for the transportation industry. When one considers the fundamental properties of these materials, it becomes abundantly clear that jatropha is a non-edible energy crop that does  not  compete  with  food  crops.  Even  in  harsh  climates  and  soil characteristics, it has a rapid growth rate and is resistant to pests and drought (Hu et al., 2022a). The yields of oil that can be extracted from jatropha plants are reliably high (Noor et al., 2018; Aleman-Ramirez et al., 2020). There is between 30 and 40 percent oil in each grain of the poisonous jatropha plant. It only takes a very small amount of water to kickstart the jatropha plant ' s growth, but once it does, it can keep producing seeds for up to four decades (Rathore et al., 2016). The most productive areas for jatropha cultivation are in South Africa, South East Asia, and Central America.

Camelina is a non-food energy crop containing a significant amount of oil, typically ranging from 38% to 43%, according to (Noor et al., 2018). It can thrive even in unfavorable terrain or soil. Its production calls for the fewest inputs possible, and it takes place as a rotating crop alongside cereals and wheat (Hu et al., 2022a). The residue leftovers after oil extraction can be provided to animals as a source of nutrition (Noor et al., 2018; Aleman-Ramirez et al., 2020). research has shown

A.I. Amhamed et al.

Fig. 4. Biofuels categories depending feedstock and production methods.

[IMAGE REMOVED]

that algae have a high lipid content, a high carbon dioxide absorption rate, a low land requirement, and a rapid growth rate.

Algae contain a significantly higher percentage of oil by weight than other oils, making them useful (Guo et al., 2016). Another advantage of algae is that they reduce the amount of competition between food and fuel. This is because algae do not impede the growth of agricultural land or water (Suchocki et al., 2021). Due to their ability to produce vast quantities of lipids and carbohydrates through the utilization of CO 2, wastewater, and sunlight (Fu et al., 2015), algae have the potential to play a significant part in the treatment of wastewater. It yields thirty times more per acre than other energy crops (Nair and Paulose, 2014). Algae have the potential to produce a wide variety of alternative fuels (Fortier, 2015). Recent research has shown that bio-jet fuel derived from microalgae  can  reduce  greenhouse  gas  emissions  throughout  its  life cycle by as much as 76% (Hu et al., 2022a). Reliable feedstocks can be made from wastes derived from various sources, such as animal or plant matter.  Several  materials  can  be  converted  into  biofuel  via  various processes, including wood products, paper products, municipal garbage, and industrial waste (Noor et al., 2018; Aleman-Ramirez et al., 2020). Energy generation and waste management are two additional benefits of converting these wastes. This is in addition to the possibility that these wastes could be converted into biofuels. If waste products are used in the production of biofuels, then there is a potential reduction in the amount of labor, land, irrigation water, fertilizer, and other needed resources (Hu et al., 2022a; Das et al., 2016).

These sources have the potential to be transformed into goods such as bio-diesel, bio-alcohols, and synthesis-based fuels (Ch ` eze and Chevallier,  2012)  as  a  result  of  improvements  in  the  processes  used  to produce biofuels (thermo-chemical and bio-chemical). In the aerospace sector, which has a higher fuel consumption than land transportation, it is  important to find a balance between economic and environmental concerns  (Ch ` eze  et  al.,  2013).  These  fuels  must  satisfy  several  requirements before being utilized successfully in the aviation industry. The following characteristics can be found in alternative aviation fuels: They are inedible, come from renewable resources, emit fewer greenhouse  gases,  burn  cleanly  and  sustainably,  and  are  compatible  with traditional fuels (Hu et al., 2022a; Wasiuk et al., 2016; Anand et al., 2016;  Edwards  et  al.,  2012;  Spence  et  al.,  2015;  Liu  et  al.,  2015; Winchester et al., 2015; Koudis et al., 2017). This leads one to believe that alternative aviation fuels could be manufactured using all of the previously listed renewable bioresources.

## 5. Possible alternative fuels for the aviation industry

Biomass for alternative fuels to be utilized in the aviation industry must ideally be compatible with existing fuel transfer processes, storage conditions, and fuel systems (Johnson et al., 2022; Lin et al., 2017; Lobo et al., 2012; Dedoussi et al., 2020). In order to implement fuels from biomass or other alternative feedstock, having a comprehensive understanding  of  the  fundamental  properties  of  aviation  fuels  is  required (Zhang  et  al.,  2020a;  Collier  et  al.,  2017).  Kerosene,  ubiquitous  in existing aviation fueling, is a product derived  from petroleum, commonly referred to as jet fuel. Examples of this type of fuel include United States (US) Jet A (European Jet A-1), Jet Propellant JP-4 (European F-40), JP-5 (European F-44), JP-7 (US only), JP-8 (F-34), JP-TS, and JP-8 I 100 (US only) (Hu et al., 2022a). Jet A, Jet A-1, JP 5, and JP 8 are derived from kerosene and contain anywhere from 8 to 18 carbons. Jet B and JP-4 are examples of naphtha-type fuels because they have between 5 and 15 carbon atom molecules. These fuels can also produce JP-4 mixtures combining kerosene, naphtha, and gasoline.

Table  1  presents  an  overview  of  the  fundamental  aspects  of  four different  types  of  fuel:  biodiesel,  ethanol,  n-butanol,  and  jet  fuel. Because  many  fuels  have  similar  characteristics,  some  fuels  can  be interchanged with one another. According to recent studies, alcohols and  biodiesel  are  the  two  main  forms  of  substitute  fuel  that  can  be derived from biomass and used in internal combustion engines. These days, fermenting the same raw material that is used to make biodiesel can result in the production of alcohols such as ethanol and butanol. This process is known as anaerobic fermentation. It is important to emphasize that substitute fuel which is manufactured using the same fundamental components as conventional fuels, possesses many of the same qualities and characteristics as their traditional counterparts. To illustrate, diesel fuel and biodiesel mixes can have ethanol or butanol added to them to be utilized  in  diesel-based  power  plants.  Moreover,  engine  performance and emissions in diesel vehicles powered by diesel fuel blended with butanol are comparable to those produced by diesel fuel blended with biodiesel.

Table 1 shows a list of the fuels currently being utilized regularly for research that can be used in the same engine in various mixtures. The fact  that  these  liquids  can  be  combined  indicates  that  their  physical

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

Table 1 Fuel characteristics of jet fuel, bio-diesel, ethanol, and n-butanol.

| Fuel                  | Molecular weight  (kg/kmol)   | Density (g/ml at 20  ℃ )        | Kinematic viscosity (mm 2  /s at 40  ℃ )   | Low heating value  (MJ/kg)      | Freezing point  ( ℃ )   | Reference                   |
|-----------------------|-------------------------------|---------------------------------|--------------------------------------------|---------------------------------|-------------------------|-----------------------------|
| Bio-diesel  (EN14214) | -                             | 0860 - 0,9                      | 3,5 - 5                                    | 35 - 43                         | -1-15                   | (Yilmaz and  Atmanli, 2017) |
| Ethanol               | 46,07                         | 0789                            | 1,08                                       | 26,8                            | -114,3                  | (Yilmaz et al., 2014)       |
| n-Butanol             | 74,12                         | 0810                            | 2,23                                       | 33,1                            | -89,5                   | (Hu et al., 2022a)          |
| Jet fuel              | ∼ 185                         | 0775 - 0848                     | 8                                          | 42,80 - 43,02                   | -47-60                  | (Lin et al., 2017)          |
| Fuel                  | Flashpoint ( ℃ )              | Autoignition  temperature ( ℃ ) | Boiling point  ℃ )                         | Vapor pressure (kPa  at 38  ℃ ) | Oxygen  content (%)     | Reference                   |
| Bio-diesel  (EN14214) | > 120                         | -                               | -                                          | -                               | -                       | (Yilmaz and  Atmanli, 2017) |
| Ethanol               | 8                             | 434                             | 78,4                                       | 13,8                            | 34,8                    | (Yilmaz et al., 2014)       |
| n-Butanol             | 35                            | 385                             | 117,7                                      | 2,27                            | 21,6                    | (Hu et al., 2022a)          |
| Jet fuel              | 38                            | 210                             | 150 - 170                                  | 14 - 21                         | -                       | (Lin et al., 2017)          |

properties are comparable and miscible -Table 2 lists possible biofuels for several modern vehicle models. Table 3 provides a listing of the fuel requirements based on the activities of commercial aircraft for safety reasons. High heat, quick atomization, quick evaporation, acceptable combustion properties, low explosion hazard, purity, little CO and CO 2 formation, low-level viscosity, strong thermal stability, and good storage are crucial for aviation fuels. Before certification, fuels must demonstrate  their  reliability  in  the  laboratory,  during  storage,  and  flight (Johnson et al., 2022; Lin et al., 2017).

Aviation fuels are required to comply with the standards that have been established by the DSA (Defense Standards Agency) in the United Kingdom and the ASTM (American Society for Testing and Materials) D1655 in the United States (Lobo et al., 2012). JP fuels intended for armed forces must comply with NATO specifications. Because of this, the United States of America (US-RFS2) and Europe (EURED) each have their own set of regulations regarding the acceptable types of sustainable and renewable alternative fuels (Carroll et al., 2022). In addition, biofuels are subject to testing and must comply with regulations.

In  the  aviation  industry,  efforts  have  been  made  based  on  the aforementioned criteria and requirements (Spence et al., 2015; Liu et al., 2015; Winchester et al., 2015; Koudis et al., 2017; Dedoussi et al., 2020) to employ biofuels as substitutes for conventional jet fuel actively. These efforts have been successful so far. The aerospace sector has adopted the usage of substitute fuel to improve fuel economy, reduce reliance on fuels based on petroleum, and protect the environment, for example, by reducing pollutants of greenhouse gases. Therefore, there is an expectation that the aviation industry will reduce its current contribution of 2% of CO 2  emissions. Flying uses a very small fraction of the fuel that other modes of transportation do (Wang et al., 2016a; Pereira et al., 2014; Dessens et al., 2014). Alternative aviation fuels are required to offer  benefits  through  various  feedstock  options,  manufacturing  processes, fuel qualities that comply with regulations, secure storage, easy transportation, and widespread use.

The process of producing aviation fuel involves the conversion of oil into jet fuel as well as other manufacturing processes. Renewable hydroprocessed jet fuels include biodiesel, hydro-processed esters and fatty acids (HEFA), ethanol and butanol converted from alcohol to jet fuel, and sugar converted to jet fuel by the fermentation of carbohydrates and hydro-carbons (Wang et al., 2016a; Chuck and Donnelly, 2014). Other renewable jet fuels include ethanol and butanol converted from alcohol to jet fuel and sugar converted to jet fuel by the fermentation of carbohydrates to hydro-carbons. When evaluating the efficiency of various

Table 2 Possible biofuels for different types of vehicles.

| Vehicle type                             | Light-use vehicles                      | Heavy-use vehicles   | Machinery   | Marine                      | Aerospace                             | Remote generation                      |
|------------------------------------------|-----------------------------------------|----------------------|-------------|-----------------------------|---------------------------------------|----------------------------------------|
| Fossil fuel type  Potential biofuel type | Gasoline/ LPG/diesel  Alcohol/Biodiesel | Diesel               | Diesel      | Fuel/Diesel oil  Bio-diesel | Jet fuels (JP)                        | Diesel/natural gas  Bio-diesel/Bio-gas |
|                                          |                                         | Biodiesel            | Biodiesel   |                             | Renewables and Synthesis -based fuels |                                        |

Table 3 Fundamental requirements for aviation/aerospace fuel.

| Operation  conditions                    | Ignition  delays    | Cold-flow  properties             | Heat release  stabilities            | Altitude  relight   |
|------------------------------------------|---------------------|-----------------------------------|--------------------------------------|---------------------|
| Environmental  aspects to be  considered | Production  process | Low levels of  CO/ CO 2  emission | Low levels  of  particulate  content | Non-  Mutagenics    |
| Supportability                           | Widely  available   | Economically  feasible            | Easy  utilization                    | Easy to  store      |

manufacturing processes, the characteristics of their products, and the substitute  fuel  criteria  of  the  aerospace  sector,  the  following  can  be observed when using the specifications from Table 3.

HEFA is typically made up of liquids that are paraffinic. To produce HEFA jet fuel, vegetable oils, cooking oil, animal fats, algae oil, and biooil  are  hydro-deoxygenated. The process results in the production of water and propane as the primary byproducts (Hu et al., 2022a). When synthesizing  HEFAs,  waste  grease,  animal  fats,  camelina  oil,  bio-oil, algal  oiloil,  jatropha  oil,  and  camelina  oil  are  the  feedstocks  considered among the most advantageous (Collier et al., 2017; Sch ¨ afer and Waitz, 2014). The technique of treating fats and oils when hydrogen is present is known as hydro-processing. This is done to deplete the feedstock  of  oxygen.  Isomerization  and  cracking  occur  after  the  hydrodeoxygenation process (Hileman et al., 2008a; Kousoulidou and Lonza, 2016). This is done so that the necessary fuel characteristics, such as low-temperature  properties,  can  be  obtained.  Even  without  mixing, high-energy biofuels like those used in hydro-processed renewable jet fuels can be utilized for their intended purpose. This has many benefits, one of which is that it reduces pollutants of particulate matter (PM), hydro-carbons, nitrogen oxides, and CO (Hu et al., 2022a; Hong et al., 2013). High-efficiency fuel automobiles (HEFAs) offer minimal tailpipe emissions, excellent heat stability, and a high cetane number. In addition, they do not contain any aromatic compounds or sulfur (Abdullah et  al.,  2016;  Fu  et  al.,  2015).  These  fuels  are  not  susceptible  to  the growth of microbes and can be safely stored for extended periods (Hu et al., 2022a; Nair and Paulose, 2014; B ´ ealu, 2017a).

The use of HEFAs in standard aviation engines does not raise any concerns  regarding  fuel  quality  and  does  not  require  any  additional engine modifications. These fuels do not cause engine deposits (Fortier, 2015; Nikla ß et al., 2019). Because of the cold flow characteristics of

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

HEFAs, higher altitude flights can benefit from using them (Suchocki et al., 2021). They have poor lubricity due to the lack of oxygen and sulfur, which can be increased by mixing them with conventional jet fuels (Fu et al., 2015; Chiaramonti and Goumas, 2019), due tois because they  lack  oxygen  and  sulfur.  The  feedstock  type  also  plays  a  role  in determining how a higher paraffin concentration will affect cold flow characteristics, such as the cold filter plugging point and the cloud point (Ch ` eze and Chevallier, 2012). Hydro-processed renewable jet fuels have a lower cetane number than conventional jet fuel, which can cause issues with fuel ignition in the engine; however, these challenges could be remedied  by  mixing  HEFAs  with  regular  fuels  (Das  et  al.,  2016). Renewable jet fuels that have been put through hydro-processing can be produced at a reasonable cost (Pachauri, 2012). It is possible to mix HEFA fuel compliant with the specifications of ASTM D7566 with regular jet fuel at a blend ratio of up to fifty percent (Hu et al., 2022a; B ´ ealu, 2017a; Nikla ß et al., 2019; Chiaramonti and Goumas, 2019; Singh, 2016; De Jong et al., 2017).

It  is  possible  to  produce  biodiesel  from  various  oils,  a  significant alternative fuel for ground transportation. Diesel engines can use biodiesel in diesel engines if combined at a specified ratio with diesel fuel (Noor et al., 2018; Aleman-Ramirez et al., 2020; Rathore et al., 2016; Energy Information Administration US, 2012). The production of biodiesel involves the process of transesterification, which results in the formation of alkyl esters of fatty acids. Because non-edible oils can be used to make biodiesel, the production costs are kept to a minimum, and there is no risk of contamination from food products. Biodiesel is a fuel that is biodegradable as well as very lubricious (Lalvani et al., 2016; Yilmaz and Atmanli, 2017; Bharadwaz et al., 2016; Yilmaz et al., 2014; Russ, 2019).

Its advantages include the fact that it is compatible with petroleum fuels, has a high flash point, is non-toxic, does not contain any sulfur in its  composition,  and  lowers  greenhouse gas emissions (Koudis et al., 2017; Dedoussi et al., 2020; Pereira et al., 2014; Dessens et al., 2014). Using  biodiesel  as  an  aviation  fuel  is  impossible  because  it  has  a significantly  lower  energy  density  than  regular  jet  fuel  (Chuck  and Donnelly, 2014).

When utilized in the aviation industry, biodiesel does not call for additional  engine  rebuilding  or  modifications  (Sch ¨ afer  and  Waitz, 2014).  The  presence  of  unsaturated  fatty  acids  and  polyunsaturated (Noor et al., 2018; Aleman-Ramirez et al., 2020), polarity, which leads to the formation of emulsions (Lalvani et al., 2016; Yilmaz and Atmanli, 2017; Bharadwaz et al., 2016; Yilmaz et al., 2014), and an inadequate supply of feedstock (Hu et al., 2022a) are some of the things that work against it. Its biodegradability, which leads to biological growth during storage and reduces the substance ' s stability (Noor et al., 2018), and its high freezing point, which raises safety concerns for high-altitude flight.

The use of biodiesel, a biofuel that belongs to the first generation, is permitted  in commercial  aircraft. Despite this,  the  requirements regarding performance and safety for this fuel still need to be met. Raw materials not fit for human consumption and not harmful to the environment are essential for producing biofuel that can be used in aircraft (Wang et al., 2016a; Wu et al., 2017; McGrath et al., 2017). Vegetable oils such as jatropha and algal oils are alternatives that can be utilized when manufacturing biofuels for aircraft. However, some fuels derived from those feedstocks have low cold flow characteristics and oxidation issues if stored in excess of six months. Several early research trials were conducted  at  high  temperatures  to  produce  bio-synthetic  paraffinic kerosene from jatropha, algae, and camelina oils (Fig. 5).

The aforementioned fuels can be combined with jet fuel in percentages ranging from 5% to 20%.However, their poor fuel characteristics prevent them from being used as jet fuels, although they positively effect the environment and the manufacturing industry. Consequently, they must undergo additional procedures to enhance the fuel quality; however, the cost of these treatments will increase (Ekici et al., 2020; Reimer and Zheng, 2017; Aregawi, 2022). In 2014, ASTM granted certification for incorporating 5 mg/kg of bio-diesel into jet fuel (Abdullah et al.,

Fig. 5. Supplies needed to produce bio jet fuel.

[IMAGE REMOVED]

2016; Hsu et al., 2021).

FT fuels are significant alternatives to fossil fuels used in internal combustion engines. These fuels are manufactured by applying innovative technical production processes (thermochemical). Syngas, composed  of  carbon  monoxide  and  hydrogen  gas,  can  be  converted catalytically into these fuels, which have a hydro-carbon composition (Hu et al., 2022a; Dagaut and Di ´ evart, 2017). Fig. 6 is an illustration of the manufacturing process that is used for both biofuel and synthetic fuel. Conditions involving the catalyst, the pressure of the process, and the  temperature  all  impact  the  hydro-carbons  spectrum  (Rojo  et  al., 2015; Melikoglu, 2017; Marrs et al., 2016). Various potential biomass feedstocks can be used to produce syngas (Zhao, 2018). FT fuels are typically  high-value,  clean-burning,  non-toxic,  do  not  emit  nitrogen oxides, contain less sulfur and aromatic material, emit fewer particulates, and have a high cetane number.

In addition, the combustion of fuel does not result in the production of carbon dioxide or hydro-carbons (Soria et al., 2022). Jet fuel produced by the FT process from various feedstocks is distinguished by its composition ' s absence of sulfur and aromatics (Aregawi, 2022; Hu et al., 2022b). In contrast to the characteristics of the feedstock, the operational  circumstances are the primary source of variations in the fuel properties of FT fuels (Hu et al., 2022a; Ch ` eze et al., 2013).

The FT method has a high cost, and its effectiveness ranges between 25% and 50% (Anand et al., 2016). In addition to having a low level of lubricity due to the lack of sulfur (Hammel, 2013; Chuck and Donnelly, 2014), FT-based fuels have a low level of power and a low combustion efficiency (Spence et al., 2015) due to their low level of energy density. However, the fuel ' s lubricity is enhanced when FT fuels are mixed with regular fuels (Aregawi, 2022; Hsu et al., 2021). According to the ASTM D7566 criteria, it is permissible to combine FT-fuel and Jet-A1 fuel in a ratio of up to 50 percent (B ´ ealu, 2017a, 2017b).

Fig. 6. The steps involved in producing biofuel and synthetic fuel.

[IMAGE REMOVED]

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

FT bio-synthesis-based paraffinic kerosene, also known as FT-SPK, is an alternative that has been investigated and used. Synthesis gas generation comes first, followed by FT synthesis, then hydrocracking, and finally, a synthetic product is produced by FT-SPK from solid biomass or coal (Lobo et al., 2012). The production of this synthetic fuel is less kind to the environment than jet fuel, although it can be used as an aviation fuel and has qualities comparable to jet fuel (Ekici et al., 2020). Converting natural gas into jet fuel using the gas-to-liquids (GTL) process is yet another approach to the production of alternative fuels (Aregawi, 2022; Dagaut and Di ´ evart, 2017). Alcohols have emerged as a significant alternative  to  internal  combustion  engines  in  recent  years.  Alcohols derived from biomass are next-generation fuels that have the potential to be used in combustion engines that run on gasoline as well as diesel. The  fermentation  of  carbohydrates  produced  by  the  hydrolysis  of biomass can be accomplished both thermally and biochemically, which results in the production of bio alcohols (Hu et al., 2022a; Wu et al., 2017; Fu et al., 2015). The fermentation of direct sources of sugar results in the production of alcohol (Lee and Mo, 2011). Wood, agricultural waste, and wastes and residues from forests are some of the biomass feedstocks  that  can  synthesize  bioalcohol  (Chouak  et  al.,  2022). N-butanol and ethanol are two potential alternative fuels that could be used in ground-based vehicles. Because of their high volatility, low flash point,  low  energy  density,  and  low-temperature  characteristics  (Aleman-Ramirez et al., 2020; Lalvani et al., 2016), neither of these alcohols are suitable for use in the aviation industry. Engine changes are necessary to use these types of alcohols as jet fuel (Bharadwaz et al., 2016; Hu et al., 2022a). Because of its high volatility (Dixit and Rehman, 2012) and  poor  fuel  characteristics  (ARSEN,  2016;  Johnson  et  al.,  2022), combining  ethanol  with  regular  jet  fuel  is  not  a  viable  choice  for high-altitude flights, which raises safety concerns. Although alcohols ' low calorific value and high heat of vaporization are significant barriers to their use as aerospace/aviation fuels, it could be feasible to adapt their  chemical  structures  with  technological  advancements  to  make them acceptable substitutes (Daggett et al., 2008; Hileman et al., 2008a; Wang et al., 2016a). To expand biofuel use in the aerospace industry, existing  manufacturing  processes  and  fuel  standards  will  need  to  be improved.  IATA  and  ICAO  have  taken  the  initiative  to  further  joint research in this area by focusing their efforts on (Hamelinck et al., 2013; Hammel, 2015, 2013; Abdullah et al., 2016; Ng et al., 2021; Zhang et al., 2020a). Beginning in roughly 2007 or 2008 and continuing until 2015, there has been an increased focus on research in this area. In 2013, the International  Air  Transport  Association  (IATA)  and  the  International Civil Aviation Organization (ICAO) accepted a resolution called "Aviation  Carbon  Neutral  Growth  Strategy  (CNG2020),"  which  outlined aggressive goals for reducing carbon emissions. The plan calls for using sustainable biofuels (drop-in) to achieve the desired societal, financial, and environmental outcomes (Chouak et al., 2022). When carrying out this kind of research, one of the most significant challenges that arose concerned financial matters. The recent drop in oil prices and subsequent price fluctuations have had a negative impact on the projection studies for the development of alternative jet fuels. For example, while the price of a barrel of oil reached $100 between 2011 and 2013, it has since  dropped  by  as  much  as  $40.  This  decline  occurred  relatively recently. Therefore, alternative fuels need to have prices comparable to those based on petroleum in addition to the environmental benefits they provide. These studies are frequently carried out with the backing and cooperation of corporations such as Boeing, Airbus, and Gulfstream in the United States of America and Europe, as well as in Brazil, South Africa, China, and Japan. The Japanese government has set a goal to have all of the aircraft it will use for the Tokyo Olympics using alternative fuels by 2020. Indonesia and the United States of America have collaborated on research to develop alternative aircraft fuel. Europe, just like  South  Africa,  is  working  on  developing  solar-jet  technology  and developing  fuels  that  meet  the  requirements  set  forth  by  the  RSB. However,  despite  a  significant  number  of  fruitful  test  flights,  the commercialization of aviation biofuels has not yet reached a sufficient

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

scale for widespread use. Table 4 demonstrates that these countries have established an objective for developing and utilizing sustainable jet fuel (Ng et al., 2021). To achieve this goal, several different experiments have  been  carried  out.  The  aerospace  industry  uses  1.5 -1.7  billion barrels of Jet A1 worldwide yearly. This demonstrates that even a small percentage  of  biofuel  use  in  the  aviation  industry  can  significantly impact the economy and the environment (Dagaut and Di ´ evart, 2017; Rojo et al., 2015; Melikoglu, 2017; Soria et al., 2022).

## 6. Alternative fuels ' effects on the environment

To successfully compete with fossil fuels, alternative fuels must have a  high  output  and  widespread  application.  Alternative  fuels  are becoming increasingly available due to the increased competition from conventional fuels and the greener environment (Wasiuk et al., 2016; Anand et al., 2016; Edwards et al., 2012; Spence et al., 2015; Liu et al., 2015; Winchester et al., 2015). The development of alternative fuels faces several challenges, the most significant of which are as follows: (1) ecological difficulties; (2) production difficulties; (3) distribution issues; (4) the availability and viability of feedstock; and (5) compatibility with conventional  fuel.  Preventing  The  greatest  challenge  is  overcoming environmental harm (Hu et al., 2022a; Guo et al., 2016; Suchocki et al., 2021; Fu et al., 2015; Nair and Paulose, 2014; Fortier, 2015; Hong et al., 2013;  B ´ ealu,  2017a).  According  to  projections  worldwide,  reducing carbon dioxide emissions is essential for the future (Kousoulidou and Lonza, 2016; K ¨ ohler et al., 2014; Hu et al., 2022b). This necessity has been acknowledged in ground and air transportation, which has led to legislative restrictions. In 2005, the aviation industry was responsible for 2.5% of all CO 2 produced by humans; however, projections indicate that by 2050, this percentage will have increased to 4.7% (Guo et al., 2016; Fortier, 2015). The radiative equilibrium of the atmosphere and, consequently,  the  climate  system  are  influenced  by  the  emissions  of aircraft engines. Using biofuels is the first step toward achieving a more realistic reduction in the greenhouse gas emissions caused by aircraft. Because  of  this,  the  aviation  industry  must  use  alternative  fuels  to comply  with  all  of  the  regulations  regarding  aviation  fuel.  If  these conditions are not met, limits will be placed on using these fuels (Daggett et al., 2008; Wang et al., 2016a). The increasing demand for bio-jet fuels has repercussions for soil fertility, the diversity of ecosystems, and the  level  of CO 2 in  the  atmosphere  (Ch ` eze  and  Chevallier,  2012). Because the use of agricultural land for the production of bio-fuels will also decrease the soil quality and the quantity of water available in the soil, eventually, there will be a shortage of food. However, biofuel from materials unsuitable for human consumption will not disrupt the food chain.  The  application  of  fertilizers  and  pesticides  will  result  in  the contamination of the water supply and the destruction of the soil (Ch ` eze et al., 2013). It is not expected that fuel production will result in any negative effects on human health (Liu et al., 2015). Despite these potential drawbacks, the research and development of substitute fuels for the aerospace sector are still in their infancy. Alternative jet fuels share a common ancestry; however, the fuel characteristics of these jet fuels must  conform  to  regulations  by  the  conditions  of  the  flight  and  the weather (Marrs et al., 2016). It is feasible to produce fuel for land-based and aerial transportation using the same primary resource. Since 2011, 22 airline companies have been responsible for more than 2000 commercial flights using biofuels generated from various resources (Abdullah et al., 2016; Ng et al., 2021). Fig. 7 displays the percentage of alternative fuels used by airline companies between 2008 and 2013, as reported  by  the  International  Air  Transport  Association  (IATA)  (39). When flying from London to Amsterdam in 2008, for the first time, Virgin Atlantic used a biofuel that was made from coconut oil.

Following the approval in 2011 of the utilization of biofuels for 50% of  all  commercial  aircraft,  the  attention  to  bio-fuels  among  those working in the aviation industry increased. However, for these alternative fuels to be promoted for use by all airline businesses, they must be competitive in cost, production, and the technical, societal, financial,

A.I. Amhamed et al.

Table 4 Goals for sustainable jet fuel consumption in various nations.

| Region /Country   | Globally   | United States   | EU          | Australia   | Germany   | Netherlands     | Indonesia   | Nordic countries   |
|-------------------|------------|-----------------|-------------|-------------|-----------|-----------------|-------------|--------------------|
| Institution       | Boeing     | FAA             | EC          | AISAF       | Aireg     | Bioport Holland | Government  | NISA               |
| Blending goal     | 1.00%      | 5.00%           | 3.00%-4.00% | 50.00%      | 10.00%    | 1.00%           | 2.00%       | 3.00%-4.00%        |
| Timespan          | 2017       | 2018            | 2020        | 2055        | 2030      | 2015            | 2016        | 2020               |

Fig. 7. From 2008 -2013, airlines used alternative fuels.

[IMAGE REMOVED]

and ecological aspects of their operation. It is anticipated that switching to alternative fuels, which do not contain sulfur, will reduce greenhouse gas emissions and other pollutants by 85 percent. ICAO was given the mandate  by  the  Kyoto  Protocol  to  investigate  various  options  for reducing emissions from aviation (Wise et al., 2017). IATA has stated that it wants to cut carbon dioxide emissions from aircraft by half by the year 2050 (Collier et al., 2017; Rojo et al., 2015; Soria et al., 2022). To accomplish this objective, the EU-RED, US-RFS, and ASTM have developed 15 aviation standards for the production of biofuel and associated procedures. Using alternative aviation fuels, which contribute to an atmosphere that is friendlier to the environment, will call for expanding these guidelines and additional research.

It is necessary to verify and quantify the environmental benefits of alternative  fuels  in  order  to  accurately  evaluate  their  impact.  The Commercial Aviation Alternative Fuels  Initiative  (CAAF)  is  currently conducting tests to assess the environmental emissions of synthetic and renewable jet fuels. Additionally, a life-cycle analysis is being performed on these fuels.

Sulfur oxide (SOX) emissions were responsible for 46 -69% of health effects  associated with aviation emissions, specifically in the form of secondary particulate matter (PM). Furthermore, a significant proportion of particulate matter (PM) emissions, ranging from 18% to 20%, were found to be secondary PM emissions resulting from nitrogen oxide (NOX) emissions. Additionally, primary PM emissions accounted for a varying percentage, ranging from 11% to 38%. A modified approach establishes a connection between mobile ground-based emission sources and their effects on human health. SOX  and NOX  are significant precursor gases for primary particulate matter emissions. Various alternative aviation fuels are currently being studied in order to mitigate the presence of particulate matter. Due to lower sulfur content or a distinct chemical composition, these substances might release reduced amounts of primary particulate matter. Recent studies have demonstrated that the  utilization  of  alternative  fuels  has  the  potential  to  substantially decrease particulate matter (PM) levels. The study focused on the B-52 TF33 engine and specific helicopter T63 engines. The study quantified particulate matter (PM) emissions originating from gas turbine engines of older models. The engines underwent testing with both conventional and synthetic fuels. There is a direct correlation between the percentage of F-T fuel used and the reduction of primary PM mass in both types of engines.

Synthetic  fuels  have  been  utilized  in  the  testing  of  modern  high bypass ratio turbofan engines to assess their emission characteristics. During November and December 2007, researchers from Missouri S &amp; T, Aerodyne Research, Inc. (ARI), and the Air Force Research Laboratory (AFRL)  conducted  investigations  on  the  emissions  of  a  commercial aircraft engine powered by alternative fuel. The study was conducted at the GE Engine Test Facility located in Peebles, Ohio. This study aimed to examine and potentially measure the emissions of particulate matter (PM)  and  hazardous  air  pollutants  (HAP)  from  a  CFM56 -7B  engine operating on a blend of 50% Fischer-Tropsch (F-T) fuel and conventional jet fuel. Initial results from the analysis of the data in this study are now accessible.

Certain alternative fuels have the potential to mitigate the greenhouse  gas  emissions  associated  with  commercial  aviation.  However, certain alternative fuels have the potential to release higher levels of carbon dioxide compared to conventional fuels. A recent study examined  the  life  cycle  of  well-to-wake  (WTW)  fuel.  The  study  utilized established production pathways, as mentioned in prior research (244). The study utilized  the  GREET framework developed by the Argonne National  Laboratory,  which  integrated  data  from  prior  publications. Carbon dioxide emissions were calculated for the entire life cycle of the aircraft, taking into account the amount of fuel energy delivered to the aircraft tank and the payload-distance flown. The second metric takes into account the changes in fuel energy content caused by the processinduced fuel consumption. Diesel was used as a substitute for Jet A in order  to  expedite  the  analysis  process.  The  estimate  provided  is considered conservative due to the similarity in distillation range between Jet A and diesel fuel, as well as the lower energy requirement for refining Jet A (Hileman et al., 2008b). Recent studies indicate that the life-cycle CO2 emissions of diesel and jet fuel are estimated to be similar, with a potential variation of a few percentage points. Furthermore, the disparity is believed to be minimal. The life-cycle carbon dioxide analysis information is provided in reference (Hileman et al., 2008b).

The term "crude to diesel fuel bar" refers to a conventional jet fuel. The biojet bar symbolizes the hydrotreatment process in the industry, where renewable oil sources such as vegetable oil are converted into diesel fuel (Hileman et al., 2008b). The process is referred to as the biojet bar. The CO2 emissions from combustion are relatively consistent due to the fact that all fuels are composed of hydrocarbons. Section 2.2 discusses  the  absence  of  carbon  dioxide  emissions  from  biomass  fuels. Transportation  emissions  are  relatively  insignificant.  Emissions  from recovery and processing activities exhibit significant variations

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

depending on the type of fuel used.

This  study  investigates  feedstock  property  and  processing  uncertainties and provides a detailed analysis of the results pertaining to fuel production. The study presents findings. By modifying assumptions regarding the efficiency of F-T processing, the type of feedstock used, and the efficiency of carbon capture in the process of converting coal to F-T  fuel,  it  is  possible  to  establish  different  scenarios,  namely  low, baseline, and high cases (refer to (Hileman et al., 2008b)).

## 7. The power to liquid process

Suppose there is not a significant drop in the demand for aviation. In that case, the only way to close this emissions gap is to switch the energy source  used  in  the  aviation  industry  from  fossil  fuels  to  renewable sources of energy. In this regard, "drop in capable" synthesis-based liquid hydro-carbon fuel is a practical alternative for the short-term. These fuels can be utilized without the need for previous fuel and combustion system adaptation, and they are physically and chemically similar to traditional jet fuel. Because of this newfound knowledge, the landscape of production routes for renewable jet fuels is now more diverse. It is distinguished by a wide variety of energy sources, feedstock types, and technologies for conversion (Michel, 2016). However, the potential effects  of  various  renewable  fuel  choices  on  the CO 2 footprint  of  the aviation industry are very different from one another and exhibit significant variation. For a significant potential impact, two essential requirements need to be satisfied: Second, the choice of renewable fuel must demonstrate significantly lower lifecycle greenhouse gas emissions compared to conventional jet fuel to be considered. Second, the specific process in question needs to have a production capacity adequate for the demand for  (aviation)  transportation  fuel,  particularly  regarding  the availability  of  feedstock  and  energy  sources.  In  addition,  regulatory boundary criteria must be satisfied before renewable production paths can be considered economically viable (although this does not necessarily imply that they can compete with conventional fuels in terms of cost).  Until  this  point,  most  attention  has  been  focused  on  pathways based on biogenic raw materials (biofuels) (Karka et al., 2021; Dodd and Yengin,  2021;  Christie  et  al.,  2017).  Despite  the  promising  biofuel technologies  currently  in  development  (ANON),  the  use  of  biogenic materials on a large scale for fuel generation often involves risks related to changes in land use and other sustainability challenges. It is debatable whether biofuels can be produced in large enough quantities to enable the energy transition in the overall transportation industry, let alone sustainably overcome the emissions gap in the aviation sector (Jering et al., 2012; Hu et al., 2022c). However, there is some evidence that biofuels may be able to play a role in the energy transition. Because of these concerns, research and development projects have been launched to develop environmentally friendly manufacturing processes that do not rely on biomass as a feedstock. Two examples of such renewable non-biogenic  technologies  are  solar-thermo-chemical  fuels  (Takriti et  al.,  2017;  Falter  and  Sizmann,  2022)  and  power-to-liquids  (PtL) (Furler, 2014; Schmidt et al., 2016).

In this part, PtL is presented as a technology that can be scaled up and is sustainable, enabling the transition of civil aviation from a fossil fueldependent to a renewable energy-dependent industry. Key PtL process phases and technical alternatives are explained, focusing on the difficulty in obtaining the required renewable energy and carbon dioxide feedstock  ( CO 2).  Reviewing  the  environmental  and  techno-economic performance  potentials  of  PtL  fuels,  current  developments  in  both their industrial use and technical development are emphasized.

The  primary  components  of  PtL  are  water,  carbon  dioxide,  and electrical  current  ( CO 2).  According  to  Fig.  8,  the  general  process  of producing PtL consists of the following essential steps: In the beginning, an  electrolyzer  will  use  water  and  alternative  forms  of  power  as  its educts to produce hydrogen (see Section 7.1). After that, hydro-carbons are created from hydrogen and carbon dioxide and carbon monoxide, and they are transformed into the desired target hydro-carbon products.

Fig. 8. The generic manufacturing process for PtL.

[IMAGE REMOVED]

The methanol method and the Fischer-Tropsch (FT) method, both depicted in Fig. 9 and described in Section 7.2, are the two primary routes currently being discussed for the production of PtL. (shown in Fig. 10 and further detailed in Section 7.3). The two possible routes for producing PtL are broken down into their essential phases and respective development stages in the following subsections.

The  first  time  that  an  electrolyzer  was  used  to  store  energy  as hydrogen was in 1891 when Paul la Cour did it (K ¨ onig, 2016). In the late 1980 s, a solar power facility in Riyadh, Saudi Arabia, was outfitted directly with a 350 kWe electrolyzer provided by the German research organization DLR. As part of the Solar-Wasserstoff-Projekt that Ludwig Bolkow  initiated,  a  power-to-hydrogen  facility  with  a  300  kWe  was officially  opened  in  the  Bavarian  Forest  in  1991.  This  facility  was designed to integrate a 360 kW solar power park. Electrolyzers on an industrial scale have historically been available for purchase as a commercial  technology.  Hydrogen  was  produced  for  several  decades throughout the 1900 s in Norway, Egypt, India, and Canada by a large number  of  large-scale  electrolyzer  units,  each  with  as  much  as  150 megawatts  of  electrical  output  (MWe).  The  provision  of  hydrogen on-site for use as generator cooling in thermal power plants was the primary application of electrolyzers during the dominance of fossil resources in the decades prior to the present. This use occurred in the kW range. The development of renewable energy sources, the industrialization of polymer electrolyte membrane (PEM) fuel cells, and the market expansion  of  power-to-gas  applications  have  replaced  conventional alkaline  electrolysis  technology  with  PEM electrolyzers. Electrolyzers with capacities ranging from a few watts to hundreds of kilowatts per unit  are  now  commercially  available  and  have  a  firm  foundation  in terms of technology. These days, products with lower single-digit MW ranges are the norm rather than the exception. Design ideas and detailed engineering  have  been  carried  out  for  multi-unit  power-to-hydrogen production facilities up to 60 and 100 MW. For instance, the French company H2V PRODUCT and the electrolyzer manufacturer Nel came to an agreement on the terms of a framework contract for power-to-gas production on an industrial scale.

The value of the contract for the first 100 MW hydrogen plant is approximately  450  million  Norwegian  Krone,  which  is  equal  to approximately 4500 Norwegian Krone per kW of input power (490 € kWe-1) (Dietrich et al., 2015). As a point of comparison, it takes a PtL plant with an installed electrolyzer production capacity of 600 MWe to

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

Fig. 9. PtL production using the Fischer-Tropsch route (including the option of using high-temperature electrolysis).

[IMAGE REMOVED]

Fig. 10. The pathway from methanol (MeOH) to PtL (including the option of using high-temperature electrolysis).

[IMAGE REMOVED]

produce 100 kt of jet fuel annually with an efficiency of 71% for the electrolysis plant and 75% for the FT plant (including upgrading), and a lower  heating  value  of  43  MJ  kg-1  of  jet  fuel;  this  is  based  on  the assumption that a low-temperature electrolysis system operates at 3750 equivalent full load hours per day. The particular investment for uninstalled low-temperature electrolysis has dropped over the last 10 years (ANON, 2023a; Markowitsch et al., 2023; Nastasi and Lo Basso, 2017), from several thousand euros per kWe (PEM) to a few hundred euros per kWe (alkaline and PEM) (alkaline and PEM). Additional cost savings are anticipated to result from scaling up the capacity of individual components  and the  entire  system.  Electrolyzers  are  a  surface-related  technology that can be produced in industrial settings, like photovoltaics or Li batteries. As a result, they benefit from the typical economies of scale associated with industrial manufacturing. When PV cumulative installed capacity  doubled  between  1980  and  2015,  costs  decreased  by  an average of 24% (James et al., 2013). Still, battery packs for electric cars saw a cost drop of 6 -9% (Wirth and Fakten, 2017) with a cumulative doubling of output. The information found in reference (Nykvist et al., 2019) suggests that PtX plants should learn at a rate of 13%. We use this learning  rate  for  alkaline  and  PEM  electrolyzers  to  estimate  future electrolyzer costs. Solid oxide electrolyzer (SOEL) technology is used in high-temperature electrolysis. Utilizing high-temperature heat, such as that  generated  by  the  exothermic  reaction  of  FT  or  the  synthesis  of methanol, is one way to reduce the required electrical energy to produce PtL. However, the efficiency benefit of high-temperature electrolysis is diminished  when CO 2 is  extracted  using  direct  air  capture  through temperature-swing adsorption technology. This is because temperature-swing adsorption technology requires a higher temperature than direct air capture (such as that from Climeworks). The high-temperature co-electrolysis of water and CO to produce hydrogen and CO is just getting off the ground in terms of research and development. Using this method, the application of reverse water-gas shift or the development of CO 2-tolerant FT synthesis would be rendered useless (see Section 7.2 on the FT pathway).

In  the  1920 s,  Franz  Fischer  and  Hans  Tropsch  developed  the  FT synthesis with the intention of initially producing liquid hydro-carbon fuels from coal. This was their primary motivation for doing so. The process ' s  primary fuel source is synthesis gas, also known as syngas. Syngas is a mixture of carbon monoxide (CO) and hydrogen ( H 2), both of which can be produced by gasifying coal. It results in the production of a variety of saturated hydro-carbons, which are denoted here as the (-C H 2) unit (Eq. (6):

<!-- formula-not-decoded -->

Syngas production using FT synthesis is relevant for PtL and other fuel  generation  processes  because  syngas  can  be  produced  from

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

practically any carbonaceous feedstock. In addition to coal, this includes dry biomass, the methane produced by the gas-to-liquids (GtL) pathway (natural  gas,  flare  gas,  or  biogas  produced  from  fermentation),  and syngas produced electrochemically from carbon dioxide and water, as is the case with the production of PtL. FT synthesis has a long and illustrious  history  in  the  industrial  world;  however,  new  manufacturing techniques have led to recent advances in FT technology. Scale is the primary factor differentiating new businesses from traditional business processes: At conventional liquefaction plants, daily production could reach tens of thousands of barrels (bpd). CtL and GtL facilities can reap significant  benefits  from  economies  of  scale  if  they  rely  on  coal  and natural gas as low-cost feedstock readily available in the surrounding area (Lauber and Jacobsson, 2016). For example, Shell ' s GtL plant in Bintulu, Malaysia, can produce 14,700 barrels per day (Liuzzi et al., 2022; Rapier, 2010). This results in annual electricity usage for a PtL plant of approximately 17.5 TWh, equivalent to 3% of the 521 TWh in demand for  electricity  in  Germany  in  2015  (Carlsson  and  Fabricius, 2005). To meet this demand, an upstream electrolysis facility with an installed capacity of at least 2 GW is required. However, in the early stages of PtL development, a scale of this kind could be more practical because of the significant financial risks involved in investing in individual facilities. The amount of local feedstock that is readily available needs to be increased to supply a large-scale FT  unit, or the  cost  of collecting a significant amount of it would be prohibitively expensive. Other new FT-based approaches that use biomass, waste streams, or natural gas supplies that are in limited supply face the same kinds of challenges. To pave the way for the development of new value chains, some companies are developing FT reactor systems with significantly lower production capacities ((ANON, 2023a, 2023a) are two references that provide an overview of developing small-scale FT technologies).

A microstructured reactor concept is a foundation for several smallscale FT industrial initiatives. These reactors are made up of parallel arrays  of  microchannels,  which  are  smaller  than  traditional  reactor tubes between one and two orders of magnitude (ANON, 2023a). The channel  dimensions  generally  range  from  0.1  to  5 mm,  and  these microchannels are arranged parallelly. In between the reactor, channels are where the coolant channels will be located. Because the diameters of the microchannels are so small, there is a significant increase in surface area in comparison to the volume of the reactor. This leads to a significant  improvement  in  temperature  control  and  enhances  heat  transmission. This is an extremely important consideration in processes like FT synthesis, which generate significant amounts of heat.

Additionally, there is a notable improvement in the transfer of mass. In  order  to  do  this,  microchannel  FT  reactor  systems  minimize  the particular reactor volume (volume per production capacity), accelerate the  process  by  a  factor  of  10 -1000,  and  boost  catalyst  productivity (formed product quantity per hour per catalyst volume) (ANON, 2023a). This  process  intensification  provides  the  potential  for  cost-effective production  at  far  smaller  capacities  than  traditional  FT  units.  Two companies supporting the commercialization of microchannel FT technology are Velocys Inc. and Ineratec GmbH. While Ineratec ' s FT technology has recently been implemented in a PtL demonstration plant in Finland  as  part  of  the  Soletair  project  (ANON,  2023c),  Velocys ' commercialization initiatives are now concentrated on GtL (LeViness et al., 2011) and BtL (ANON, 2023b) projects. The goal of this project is to demonstrate the entire PtL process chain, which includes the production of renewable electricity, the production of hydrogen through PEM electrolysis, the provision of CO 2 from direct air capture (DAC), the generation of CO by RWGS, the synthesis of FT, and refinement to fuel products.

One of the most significant advantages of using FT as a basis for fuel synthesis is the exceptional adaptability of the generated fuels for use in various transport sectors. In terms of aviation, commercial aviation has authorized the use of FT-based synthetic jet fuel in mixes up to 50% of conventional  jet  fuel  (ANON,  2023d).  This  approval  is  significant because it applies to all FT-based pathways and is not specific to any one

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

type of feedstock. The only requirement is that the fuel must be "wholly derived from synthesis gas via the Fischer-Tropsch (FT) process using Iron or Cobalt catalyst." Then it must be refined to meet the established specifications (ANON, 2023d).

The creation of methanol as an intermediate product is a substitute for FT synthesis as a liquefaction method. The ternary Cu-ZnO-Al2O3 catalyst  is  used  nowadays  to  industrially  synthesize  methanol  from synthesis gas, which is commonly derived from coal or natural gas (Yang et al., 2021), Eq. (7).

<!-- formula-not-decoded -->

When there is a small amount of CO 2  in the input stream, around 10%, the reaction is dramatically sped up (Qi and Jiang, 2010). Current research efforts are concentrated on creating catalysts that enable direct hydrogenation of CO 2  without the need for an earlier RWGS reaction to produce CO (Zhang et al., 2020b), Eq. (8).

<!-- formula-not-decoded -->

The direct conversion of CO 2 presents a number of challenges from a technological standpoint, particularly in light of the frequently exceeded pressure requirements of 30 MPa for promising reaction performance (Kroyan et al., 2022). Despite this, Carbon Recovery International (CRI) possesses a commercial facility for producing methanol dependent on the direct interaction of CO 2  with hydrogen that is generated electrolytically (Monteiro et al., 2022). Since its operations in 2012, the CRI plant in Iceland has generated an annual output of 4000 metric tons (t) of methanol (Walls and Rios-Solis, 2020). Methanol is a versatile raw ingredient that is used in the chemical industry. It is also a significant commodity, with production close to 80 Mt per year in 2016 (ANON, 2023e)  and  a  significant  market  size.  In  addition,  it  is  an  essential component in producing various fuels for vehicles, including biodiesel and methyl ethers, such as dimethyl ether (DME).

Additionally, methanol has the potential to be used as a blendstock in gasoline (Douven et al., 2019), and currently, commercial pilot projects are investigating the possibility of using pure methanol on its own as a marine  fuel  (K  Bharath  and  Arul,  2020).  It  is  an  intriguing  idea, particularly  from  the  standpoint  of  the  aviation  industry,  to  convert methanol into liquid hydro-carbon compounds that have the potential to be  useful  as  synthetic  jet  fuel.  In  addition  to  the  more  well-known methanol-to-gasoline  (MtG)  technology,  which  is  now  utilized  in several commercial units, Mobil has demonstrated its ability to convert methanol into middle distillate fuels (diesel and kerosene). Both the MtG process and the manufacturing of distillate fuels from methanol (ANON, 2023f) require shape-selective zeolite catalysts, particularly the ZSM-5 zeolite catalyst. The process of producing distillate fuels, depicted in Fig. 11, involves the oligomerization of light olefins after converting those olefins to methanol via moderate hydrotreatment and fractionation.

It is possible to adjust the procedure to produce yields of more than 80 percent of the desired fraction (distillate or gasoline) (Tabak et al., 1986). It generates products that fall within the categories of distillate and gasoline, respectively. Both the conversion of methanol to olefins and the subsequent synthesis of distillate  were  tested  successfully  at Mobil facilities in the 1980 s, and the results showed promising yields, efficiencies,  and  selectivities  (ANON,  2023f;  Tabak  et  al.,  1986).  According  to  the  findings  of  an  analysis  of  the  quality  of  the  distillate fractions (ANON, 2023f), certain diesel and jet fuel standards have been satisfied. Mobil ' s methanol-to-distillate pathway can be suitable for the production of 100% drop-in competent synthetic jet fuel because the current fuel standard, ASTM D7566, requires a minimum composition of 8% aromatics. As a result of the fact that the process also produces aromatic compounds, the pathway has the potential to be suitable for this purpose. However, neither the methanol route nor the approval process established by the American Society for Testing and Materials (ASTM) has  been  implemented  into  Mobil ' s  methanol-to-distillate  process.

A.I. Amhamed et al.

Fig.  11. The basic workflow for producing distillate fuels from methanol at Mobil  is  as  follows:  Light  olefins  first  emerge  when  methanol  and  dimethyl ether (DME) are combined. These higher olefins then grow further, oligomerize to  create  higher  branched  or  cyclic  species,  and  undergo  moderate  hydrotreatment  to  produce  branched  (iso)  and  cyclic  paraffin  as  well  as  aromatic compounds.

[IMAGE REMOVED]

Therefore,  additional  exhaustive  tests  are  required  to  evaluate  the quality decrease for diesel or jet fuel applications, even if preliminary results (ANON, 2023f) do not indicate a lower appropriateness than in the case of other synthetic jet fuels previously approved. This is because diesel and jet fuel applications require higher quality.

Concentrated carbon dioxide can be obtained through three primary means: I from fossil sources such as coal, oil, or gas combustion flue gas; (ii) from mineral sources such as geothermal energy and cement production;  and  (iii)  from  renewable  sources  such  as  biogas  upgrading, ethanol production, and air extraction. The most advanced method for separating CO 2 from  concentrated  sources  is  scrubbing  with  amines (Avidan,  1988;  Bharath  and  Arul  Mozhi  Selvan,  2021).  The  main method described for direct air CO 2  collection is scrubbing with potassium  or  sodium  hydroxide  and  subsequent  electrodialysis  (Ratnasari et al., 2020; Zhang and Desideri, 2020; Song, 2006). Temperature swing adsorption (TSA)mainly aims to extract CO 2 directly from the air (Rosen and Koohi-Fayegh, 2017). The cost and effectiveness of this study are evaluated  by  considering  direct  air  capture  using  temperature  swing adsorption/desorption, with the sorbent being regenerated using low-temperature heat (95 ℃ ). Climeworks (ANON, 2023g), a company based in Switzerland, was the technical and economic data source. CO 2 liquefaction and buffer storage have a few different goals in mind, two of which are the purification of the CO 2  input and the support for decoupling the (variable) renewable power supply from the production of PtX. To synthesize FT successfully, the reaction must produce CO in addition to  hydrogen.  Therefore, CO 2 needs  to  be  converted  into  CO  via  the water-gas shift in reverse (RWGS). Because it is currently only established at smaller sizes, the RWGS needs to be scaled up to achieve an industrially significant capacity. This is necessary because the current situation makes it difficult to manufacture PtL commercially. The immediate production of hydrogen gas and carbon monoxide can be achieved through the co-electrolysis of carbon dioxide and water (Peters et al., 2022). Both carbon monoxide and carbon dioxide have the potential to serve as reactants in the production of methanol, which is the primary product of the PtL reaction.

## 8. Demand for renewable power sources and carbon dioxide supply

According to the environmental study, to produce sustainable PtL fuels, it is necessary to generate renewable CO 2  and renewable power. Even though there is widespread agreement that renewable energy is necessary, there is still a debate in the public arena about the environ-

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

mental impact of the many different sources of CO 2  that are used in the production of PtL fuels (or generically of fuels from processes that use CO 2  as a feedstock). The requirement for renewable power and renewable CO 2  was made abundantly clear by life cycle assessment (LCA) assessments  (Reznicek  and  Braun,  2020;  Van  Der  et  al.,  2014).  It  is demonstrated here quantitatively in an easily understandable manner based on general energy and mass balances. As a point of departure, one begins  by  measuring  the  specific CO 2 emissions  that  result  from  the combustion  of  liquid  hydro-carbon  fuels,  which  are  abbreviated  as (-C H 2-) for ease of comprehension, Eq. (9).

<!-- formula-not-decoded -->

When  1 kg  of  C H 2 (14 amu)  is  burned,  it  emits  3.14 kg  of CO 2 (44 amu). Given that jet fuel typically has an energy density of 43.2 MJ kg GLYPH&lt;0&gt; 1 ,  the specific CO 2 emissions (CE) from burning fuel are approximately equal to 262 g CO 2 kWhel GLYPH&lt;0&gt; 1 . When calculating acceptable levels of carbon emissions, a breakeven criterion is arrived at by multiplying total emissions with those specific to electricity production. The effectiveness of the conversion of fuel, Eq. (10)

<!-- formula-not-decoded -->

For an average PtL energy conversion efficiency, the specific breakeven  emissions  (Tables  5  and  6)  range  from  approximately  100 g CO 2 kWhel GLYPH&lt;0&gt; 1 to 140 g CO 2 kWhel GLYPH&lt;0&gt; 1 . Compared to conventional fuels, greenhouse gas emissions can be significantly cut only if the specific emissions of the electrical input are significantly lower. This is the only condition under  which  this  goal  can  be  achieved.  However,  the  average CO 2 emissions  from  fossil  fuel  production  are  significantly  higher.  These emissions range from 800 to 1300 g CO 2 kWhel GLYPH&lt;0&gt; 1 for coal-fired facilities and from 380 to 600 g CO 2 kWhel GLYPH&lt;0&gt; 1 for power plants powered by natural gas (Falter  et  al.,  2016).  It  is,  therefore,  very  unsustainable  to  produce PtL-based fuel using electric energy that was produced from fossil fuels. Even a small percentage of fossil fuels in the power mix can ruin the GHG balance of PtL fuels. As a result, it is producing PtL-based fuel using electric energy that was produced from fossil fuels. Now, based on the energy and mass balance of an example process chain using ambient CO 2 in  comparison to the  usage  of  fossil CO 2 extracted  from a  coal-fired power station, the influence of the CO 2  source on the GHG balance of PtL fuel generation is explored. This is done to understand better how the CO 2  source affects the GHG balance (Fig. 12).

In the interest of keeping things as simple as possible, any carbon loss that  may  occur  during  the  manufacturing  process  is  disregarded.  It should come as no surprise that CO 2 in the atmosphere is the only way to complete the carbon cycle.

On the other hand, CO 2 obtained from fossil fuels will invariably accumulate in the atmosphere and contribute to the effect of greenhouse gases. In order to prevent counting the same amount of CO 2  twice, the total amount of emissions must be split between the two product streams (177 kJ mol ℃ GLYPH&lt;0&gt; 1 electricity and 602 kJ mol ℃ GLYPH&lt;0&gt; 1 fuel). According to the energy allocation, the fuel product should be responsible for approximately 77% of the overall emissions, while power generation should be responsible  for  23%.  This  would  leave  the  final  fuel  combustion responsible for approximately 56 g CO 2 MWhel GLYPH&lt;0&gt; 1 . When additional contributions are considered in a good LCA, such as fugitive CO 2  emissions during  flue  gas  collection  or  gas-to-liquids  conversion,  producing particular GHG emissions higher than those from conventional fuel is simple. This is the case because it is simple to produce certain GHG emissions higher than those from conventional fuel. Because the specific consumption of renewable electricity is significantly  higher  than  the corresponding generation of conventional electricity ( &gt; 1000 kJ mol ℃ GLYPH&lt;0&gt; 1 ),  which  is  177 kJ mol ℃ GLYPH&lt;0&gt; 1 ,  switching  to  renewable electricity from a fossil power plant is an extremely efficient method for lowering overall emissions.

The production of PtL fuel using a coal-fired power plant as the CO 2 source is not feasible because the energy balance that results from the

A.I. Amhamed et al.

Table 5 Techno-economic information on a low-temperature electrolysis facility producing PtL fuel today.

| Technical key data       | Technical key data   | Electricity input [MW]           |                     |                              |                                    | Efficiency [%]                 |
|--------------------------|----------------------|----------------------------------|---------------------|------------------------------|------------------------------------|--------------------------------|
|                          |                      | Electricity input [MW]           | [MWLHV]             | [t h - 1 ]                   | [kt yr - 1 ]                       | Efficiency [%]                 |
| Methanol pathway         | Direct air capture   | 76                               | 29                  | 2.4                          | 10                                 | 39                             |
| Methanol pathway         | Concentrated  source | 60                               | 29                  | 2.4                          | 10                                 | 48                             |
| Fischer-Tropsch  pathway | Direct air capture   | 73                               | 28                  | 2.4                          | 9                                  | 39                             |
| Fischer-Tropsch  pathway | Concentrated  source | 60                               | 28                  | 2.4                          | 9                                  | 47                             |
| Investment               |                      |                                  |                     |                              |                                    |                                |
| CO2  source              |                      | Electrolysis (low temp.)  [M € ] | H2  storage  [M € ] | CO2 supply  [M € ]           | Synthesis  &  conditioning  [M € ] | Total [M € ]                   |
| Methanol pathway         | Direct air capture   | 28                               | 3                   | 55                           | 19                                 | 105                            |
| Methanol pathway         | Concentrated  source | 28                               | 3                   | 8                            | 19                                 | 58                             |
| Fischer-Tropsch  pathway | Direct air capture   | 28                               | 30                  | 55                           | 18                                 | 131                            |
| Fischer-Tropsch  pathway | Concentrated  source | 28                               | 30                  | 8                            | 18                                 | 84                             |
| Specific costs           |                      |                                  |                     |                              |                                    |                                |
| CO2  source              |                      | Jet fuel  [ €  GJLHV - 1 ]       | [ €  t - 1 ]        | Sensitivity (optimistic) [%] | Sensitivity (optimistic) [%]       | Sensitivity (pessimistic)  [%] |
| Methanol pathway         | Direct air capture   | 95.0                             | 4100                | - 28  +                      | - 28  +                            | 4.1                            |
|                          | Concentrated  source | 71.0                             | 3062                | - 30                         | - 30                               | + 5.5                          |
| Fischer-Tropsch  pathway | Direct air capture   | 97.7                             | 4215                | - 27                         | - 27                               | + 4.0                          |
| Fischer-Tropsch  pathway | Concentrated  source | 75.2                             | 3245                | - 28  +                      | - 28  +                            | 5.2                            |

Table 6 Techno-economic information on a low-temperature electrolysis facility producing PtL fuel 2050.

| Technical key data       | Technical key data   | Electricity input [MW]           | Fuel output         | Fuel output                  | Fuel output                        | Efficiency [%]                 |
|--------------------------|----------------------|----------------------------------|---------------------|------------------------------|------------------------------------|--------------------------------|
|                          |                      | Electricity input [MW]           | [MWLHV]             | [t h - 1 ]                   | [kt yr - 1 ]                       | Efficiency [%]                 |
| Methanol pathway         | Direct air capture   | 760                              | 319                 | 26.6                         | 100                                | 42                             |
| Methanol pathway         | Concentrated  source | 594                              | 319                 | 26.6                         | 100                                | 54                             |
| Fischer-Tropsch  pathway | Direct air capture   | 729                              | 310                 | 25.8                         | 25.8                               | 42                             |
| Fischer-Tropsch  pathway | Concentrated  source | 588                              | 310                 | 25.8                         | 97                                 | 53                             |
| Investment               | Investment           | Investment                       | Investment          | Investment                   | Investment                         | Investment                     |
| CO2  source              |                      | Electrolysis (low temp.)  [M € ] | H2  storage  [M € ] | CO2  supply  [M € ]          | Synthesis  &  conditioning  [M € ] | Total [M € ]                   |
| Methanol pathway         | Direct air capture   | 140                              | 3                   | 359                          | 100                                | 602                            |
| Methanol pathway         | Concentrated  source | 140                              | 3                   | 45                           | 100                                | 288                            |
| Fischer-Tropsch  pathway | Direct air capture   | 140                              | 3                   | 359                          | 100                                | 622                            |
| Fischer-Tropsch  pathway | Concentrated  source | 140                              | 30                  | 45                           | 94                                 | 308                            |
| Specific costs           | Specific costs       | Specific costs                   | Specific costs      | Specific costs               | Specific costs                     | Specific costs                 |
| CO2  source              |                      | Jet fuel  [ €  GJLHV - 1 ]       | [ €  t - 1 ]        | Sensitivity (optimistic) [%] | Sensitivity (optimistic) [%]       | Sensitivity (pessimistic)  [%] |
| Methanol pathway         | Direct air capture   | 39.8                             | 1719                | - 44                         | - 44                               | + 4.9                          |
| Methanol pathway         | Concentrated  source | 28.0                             | 1206                | - 43  +                      | - 43  +                            | 7.0                            |
| Fischer-Tropsch  pathway | Direct air capture   | 42.7                             | 1841                | - 41                         | - 41                               | + 4.6                          |
| Fischer-Tropsch  pathway | Concentrated  source | 31.3                             | 1352                | - 39  +                      | - 39  +                            | 6.2                            |

mass balance across the fuel production chain is extremely negative, resulting  in  an  extremely  negative  energy  balance.  The  justifications presented earlier apply to power plants that burn coal. Table 6 illustrates key patterns for long-term carbon neutrality (Beer et al., 2018), although the scope of this paper does not permit an exhaustive investigation of all significant CO 2  sources: PtL fuels made from fossil CO 2  sources cannot be maintained over the long term because they cause an increase in the amount of carbon dioxide that is released into the atmosphere when they  are  burned.  Early  PtL  initiatives  may  consider  using  biological sources because CO 2  can be captured through fermentation operations at  an  affordable  price  (biogas  upgrading,  ethanol  production).  The availability  of  biogenic CO 2 is  a  major  factor  that,  over  time,  will significantly impact the size of the potential market for PtL fuel. As a consequence of this, the manufacturing of truly sustainable PtL fuel at the  scale  of  future  fuel  demand  requires  the  development  of CO 2 extraction from the air.

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

Fig. 12. Simple process diagram for 1 mol of carbon atoms along a chain of fuel generation in a mass and energy balance; for clarity, zero carbon loss is assumed. Using atmospheric CO 2  completes the carbon cycle, but fossil CO 2  causes more greenhouse gases in the atmosphere. The fuel product has a higher specific energy content than electricity (602 kJ mol ℃ GLYPH&lt;0&gt; 1 fuel vs. 177 kJ mol ℃ GLYPH&lt;0&gt; 1 electricity), so the entire emissions must be allocated to it. The amount of renewable power required for the synthesis of fuel (1204 kJ mol ℃ GLYPH&lt;0&gt; 1 ) exceeds the amount of conventional electricity produced.

[IMAGE REMOVED]

## 9. Selected simulation cases of study

## 9.1. Description and methodology of the selected cases of study

Based on the conducted literature review conducted in Sections 1 -8, an Aspen plus model has been developed (Fig. 13 and Table 7) to estimate the fundamental properties of the combustion flue gases (namely; temperature, heat capacities ( cp and cv ), heat capacity ratio ( cp / cv )). In addition, the model has been developed to simulate the performance (thrust, power, and the corresponding aircraft range) of a CFM56 -7B turbofan engine using alternative fuels. The operation conditions of the CFM56 -7B turbofan engine are specified in Table 7 (Aydin et al., 2015). As  highlighted  by  Mehmet  and  Onder  (Cilgin  et  al.,  2018),  the CFM56 -7B turbofan engine could be modeled by assuming the JET-A1 fuel as the baseline conventional fuel of this engine. Therefore, it has been adopted in this study as the baseline fuel. In addition, as reported by Padfield et al (Padfield et al.)., the Kerosene (30%)-gasoline (70%) composition  is  another  common  fuel  blend;  therefore,  it  has  been selected for this study as a baseline fuel to benchmark the performance of the other selected alternative fuels.

Based  on  the  conducted  literature  review  in  Sections  1 -8,  the selected alternative fuels which are currently being utilized regularly for research  and  can  be  used  in  the  same  engine  in  various  mixtures (namely, biodiesel (Yilmaz and Atmanli, 2017), ethanol (Yilmaz et al., 2014), n-butanol (Hu et al., 2022a)). Moreover, another fuel blend has been selected in this study which contains 70% of ammonia and 30% blend of hydrogen. This fuel blend has been selected as it has shown a high  cycle  efficiency  (open  cycle  simple  gas  turbine)  compared  to methane (Aalrebei et al., 2022b). In addition, the aerodynamic properties  of  the  combustion  flue  gas  produced  by  combustion  of  the NH3(70%)- H2(30%) fuel have been characterized in previous research (Alrebei et al., 2022c). The NH3(70%)-H2(30%) has been proposed in the literature ((Amhamed et al., 2022b) and (Hamdan Al Assaf et al., 2022b))  as  it  offers  decarbonized  energy  while  showing  comparable performance to conventional fuels (Hamdan Al Assaf et al., 2022b).

As highlighted in Section 7, alternative fuels shall be utilized without the need for conducting any changes to the currently adopted jet engines and the fuel storing capacities within an aircraft (Michel, 2016). This essentially means that both the air intake (determined by the jet engine ' s geometry)  and  fuel  intake  (determined  by  the  fuel  storing  capacity within an aircraft) shall be maintained unchanged for all fuels (Alrebei et al., 2022a). Therefore, the performance of the CFM56 -7B turbofan

Fig. 13. Aspen Plus model for the CFM56-7B turbofan engine.

[IMAGE REMOVED]

A.I. Amhamed et al.

Table 7 Aspen Plus model setups and assumptions for the CFM56-7B turbofan engine.

| Parameter                                             | Value                                          | Reference                                  |
|-------------------------------------------------------|------------------------------------------------|--------------------------------------------|
| Air intake:                                           |                                                |                                            |
| Mass flow rate [kg/h]                                 | 1299600                                        | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Pressure [bar]                                        | 1.004                                          | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Temperature [ ℃ ]                                     | 14.85                                          | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Composition [Mass. %]                                 | 78.09 (N2)-20.95(O2)-                          | (Morley, 2005)                             |
| Fan:                                                  | 0.96(Ar)                                       |                                            |
| Mass flow rate [kg/h]                                 | 1299600                                        | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Discharge Pressure [bar]                              | 1.636                                          | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Bypass:                                               |                                                |                                            |
| Core mass flow rate [kg/h]                            | 213120                                         | (Aydin et al., 2015;                       |
| Fan exhaust [kg/h]                                    | 1086480                                        | Cilgin et al., 2018)  (Aydin et al., 2015; |
| Low-pressure compressor                               |                                                | Cilgin et al., 2018)                       |
| (LPC):    Mass flow rate [kg/h]                       | 213120                                         | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Discharge Pressure [bar]                              | 3.71                                           | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Outlet Temperature [ ℃ ]                              | 169.66                                         | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Isentropic efficiency [%]                             | 85                                             | (Fawwaz Alrebei  et al., 2019b)            |
| Mechanical efficiency [%]                             | 99                                             | (Fawwaz Alrebei  et al., 2019b)            |
| High-pressure compressor  (HPC): Mass flow rate [kg/  | 213120                                         | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Discharge Pressure [bar]                              | 33.38                                          | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Outlet Temperature [ ℃ ]                              | 667.21                                         | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Isentropic efficiency [%]                             | 85                                             | (Fawwaz Alrebei  et al., 2022b)            |
| Mechanical efficiency [%]                             | 99                                             | (Fawwaz Alrebei                            |
| Fuel intake:    Mass flow rate [kg/h]                 | 4622.4                                         | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Pressure [bar]                                        | 35                                             | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Temperature [ ℃ ]                                     | 14.85                                          | (Aydin et al., 2015;  Cilgin et al., 2018) |
| Combustion:                                           |                                                |                                            |
| Mass flow rate [kg/h]                                 | 213120                                         | (Aydin et al., 2015;                       |
| Discharge Pressure [bar]                              | 31.715                                         | Cilgin et al., 2018)  (Aydin et al., 2015; |
| Reactor model                                         | RGibbs                                         | Cilgin et al., 2018)  (Alrebei et al.,     |
| Fuel blends (molar fractions)                         |                                                |                                            |
| NH3-H2                                                | NH3(70%)-H2(30%)                               | (Alrebei et al.,  2022e)                   |
| Biodiesel                                             | Specified in Aspen plus  database              | (Haydary, 2019)                            |
| Methane                                               | (Hsu et al., 2021).                            | (Amhamed et al.,  2022b)                   |
| Ethanol                                               | Methane: 100%  Ethanol: 100%                   | (Yilmaz et al., 2014)                      |
| n-butanol  Jet fuel                                   | Specified in Aspen plus  database (Hsu et al., | (Haydary, 2019)  (Padfield et al.)         |
| JET-A1                                                | 2021).  Kerosene (30%)-gasoline                | (Aydin et al., 2015)                       |
| High-pressure turbine (HPT):    Mass flow rate [kg/h] | (70%) C12H23 (100%)                            | (Aydin et al., 2015)                       |
| Discharge Pressure [bar]                              | 213120  8.9                                    | (Aydin et al., 2015)                       |

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

| Table 7  ( continued )      |               |                                 |
|-----------------------------|---------------|---------------------------------|
| Parameter                   | Value         | Reference                       |
| Isentropic efficiency [%]   | 87            | (Fawwaz Alrebei  et al., 2022b) |
| Mechanical efficiency [%]   | 99            | (Fawwaz Alrebei  et al., 2022b) |
| Low-pressure turbine (LPT): |               |                                 |
| Mass flow rate [kg/h]       | 213120        | (Aydin et al., 2015)            |
| Discharge Pressure [bar]    | 2.007         | (Aydin et al., 2015)            |
| Isentropic efficiency [%]   | 87            | (Fawwaz Alrebei  et al., 2022b) |
| Mechanical efficiency [%]   | 99            | (Fawwaz Alrebei  et al., 2022b) |
| Calculation method          | Peng-Robinson | (Cilgin et al., 2018)           |

engine using alternative fuels has been evaluated within the same regular fuel and air mass flow rates as the conventional fuel (JET-A1)(i.e., total  air  mass  flow  rate = 1299600 kg/h, air core mass flow rate = 213120 kg/h  and  fuel  mass  flow  rate = 4622.4 kg/h)  (Aydin  et  al., 2015; Cilgin et al., 2018). Table 7 specifies the Aspen Plus model setups and assumptions for the CFM56 -7B turbofan engine (Aydin et al., 2015; Cilgin et al., 2018; Fawwaz Alrebei et al., 2019b, 2022b; Alrebei et al., 2022d, 2022e, 2020; Alrebei, 2019b; Haydary, 2019).

## 9.2. Temperatures of the combustion flue gases

To avoid engine failure or unexpected combustion, combustion flue gases must be assessed on turbine blades for any suggested alternate fuel. Raising the turbine intake turbine temperature is a common gas turbine efficiency improvement method. Nevertheless, turbine blades must resist greater temperatures which implies applying major changes to  the  turbine  section  of  the  jet  engine.  Therefore,  to  avoid  these changes, it is crucial to plot the temperatures of the combustion flue gases  of  alternative  fuels  in  comparison  to  the  conventional  jet  fuel ((Kerosene (30%)-gasoline (70%) or JET-A1). As shown in Fig. 14, all the selected alternative fuels have demonstrated relatively comparable temperatures to the JET-A1 Kerosene-gasoline jet fuels (i.e., 1328.11 ℃ and 1459.89 ℃ , respectively). In fact, the temperatures of the combustion flue gases of all the other alternative fuels were lower than jet fuels (JET-A2  and  Kerosene-gasoline),  except  for  CH4.  However,  the  temperature of the combustion flue gases of CH4  (1459.89 ℃ ) is less than the melting point of titanium (1668 ℃ ) which is used in the CFM56 -7B turbine blades (ANON). This essentially means that the turbine blades would  most  likely  withstand  the  flue  gas  temperatures  of  the  other alternative fuels without adjusting the currently adopted blade cooling method.

## 9.3. Exergies of the combustion flue gases

Exergy, by definition, measures the availability of energy that can be transferred into useful work (Ebadi and Gorji-Bandpy, 2005). Therefore, plotting the exergy of the combustion flue gases in a turbofan engine indicates the availability of energy in the combustion flue gases to be converted into useful work through the turbine sections (LPT and HPT) before the system reaches the equilibrium state. As shown in Fig. 15, the molar exergies of the JET-A1 and kerosene-gasoline combustion flue gases are 35911 kJ/kmol and 37974 kJ/kmol, respectively. While all the  other  alternative  fuels  have  demonstrated  a  comparable  exergy performance  to  the  conventional  jet  fuels,  lower  levels  of  exergies (except  for  CH4 fuel)  have  been  demonstrated,  indicating  that  the available energy from these fuels to be transferred into work is lower than the conventional fuels (JET-A1 and kerosene-gasoline).

However, for the CH4 fuel, the exergy level has been higher than both conventional  fuels.  This  essentially  means  that  the  CH4  fuel  has  the potential to further exhibit  a higher  level of  work compared to conventional jet fuels. However, this also implies that the currently adopted

A.I. Amhamed et al.

Fig. 14. Temperatures of the combustion flue gases of CH4, NH3(70%)-H2(30%), Jet fuel (Kerosene (30%)-gasoline (70%)), JET-A1, biofuel (from vegetable source), n-butanol and ethanol.

[IMAGE REMOVED]

Fig. 15. Molar and mass exergies and the exergy flow rate for the combustion flue gases of CH4, NH3(70%)-H2(30%), Jet fuel (Kerosene (30%)-gasoline (70%)), JETA1, biofuel (from vegetable source), n-butanol and ethanol.

[IMAGE REMOVED]

turbine  configuration  in  the  CFM56 -7B engine shall be  further  optimized (modified) to extract more work from the energy available in the CH4 fuel.

For the NH3-H2  fuel blend, the exergy level in the flue gases was significantly lower than the conventional fuels (i.e., 70% and 74% of the molar  exergy  for  the  kerosene-gasoline  and  JET-A1  fuel  blends, respectively), highlighting a lower potential for this blend to replace the conventional jet fuels, compared to the other alternative fuels.

## 9.4. Turbines power

As shown in Fig. 16, the conclusions made from the exergy results have been further attested by the power results plotted for the turbine sections (HPT and LPT). The patterns of the turbines ' powers followed

Fig. 16. Turbines total power, compressors total power, and net power for CH4, NH3(70%)-H2(30%), Jet fuel (Kerosene (30%)-gasoline (70%)), JET-A1, biofuel (from vegetable source), n-butanol and ethanol.

[IMAGE REMOVED]

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

the  same  pattern  as  the  exergy  pattern  (i.e.,  the  highest  power  was demonstrated by the CH4 combustion flue gases, followed by kerosenegasoline, JET-A1, biofuel, n-butanol, ethanol, and NH3-H2, respectively).

## 9.5. Thrust and range

To correlate the net power produced by each alternative fuel ( Palt ) to the power produced by the conventional fuels ( Pconv ), the term ω alt , conv is introduced in this paper and defined in Eq. (11), where the subscripts (alt) and (conv) denote alternative and conventional fuels, respectively.

ω alt , conv represents the ratio of power produced by alternative fuel to the power produced by conventional fuel using the same turbofan engine and operating conditions.

<!-- formula-not-decoded -->

As highlighted in Section 7, alternative fuels shall be utilized without the need for conducting any changes to the currently adopted jet engines,  operation conditions, and the fuel-storing capacities within an aircraft (Michel, 2016). This essentially means that the parameters listed in Table 8 shall remain unchanged.

The power to thrust ( F ) correlation is defined in Eqs. 12 -13 (Saravanamuttoo et al., 2001). Dividing Eq. 13 by Eq. 12 yields Eq. 14. Under the conditions specified in Table 8 ( Valt = Vconv ), Eq. 14 can be reduced to Eq. 15. Substituting Eq. 12 into 15 yields Eq. 16.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Therefore, ω alt , conv could  be  used  to  represent  the  ratio  of  thrust produced by alternative fuel to the thrust produced by conventional fuel under the conditions specified in Table 8 (Fig. 18).

The range ( R ) is defined as the maximum distance that the aircraft can fly within the maximum time ( t max ). R is correlated to the aircraft velocity ( V ) and the maximum flight time ( t max ) by Eq. (17) (Mair and David, 1996). At a constant cursing velocity (i.e., Drag ( D ) equals the generated thrust ( F )), aircraft velocity is correlated to thrust through Eq. (18) (Mair and David, 1996). Solving Eq. (18) for V yields Eq. (19). Substituting Eq. (19) into (17), yields Eq. (20). The maximum flight time ( t max ) is correlated to fuel load ( M ) and the fuel flow rate ( mf ) through Eq. (21) (Mair and David, 1996). Substituting Eq. (21) into (20) yields Eq. (22).

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Table 8

The parameters which to be maintained unchanged when alternative fuels are used.

## Parameter

Aircraft velocity ( V ) ; thus, =

Valt Vconv Cdconv Aconv alt conv mf alt mf conv

Aircraft drag coefficients ( Cd ); thus, Cdalt =

Aircraft reference area ( A ); thus, Aalt =

Same flying altitude; thus, ρ = ρ

Same fuel load ( M ) and fuel mass flow rate ( mf ); thus, Malt = Mconv and =

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

To correlate the range available using the alternative fuel ( Ralt ) to the range available using the conventional fuels ( Rconv ), the term α alt , conv is introduced in this paper and defined in Eq. (23). Substituting Eq. (22) into (23) yields Eq. (24).

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Under  the  conditions  specified  in  Table  8  ( Malt = Mconv , mf alt = mf conv , ρ alt = ρ conv , Cdalt = Cdconv, and Aalt = Aconv ),  Eq.  (24)  can  be reduced into Eq. (25).

<!-- formula-not-decoded -->

Therefore, substituting ω alt , conv values (shown in Fig. 16) into Eq. (25) yields α alt , conv , which correlates the range available using the alternative fuel  ( Ralt )  to  the  range  available  using  the  conventional  fuels  ( Rconv ), Fig. 18.

As shown in Figs. 18 and 19, CH4 fuel provides 45% and 22% higher thrust compared to the JET-A1 and kerosene-gasoline conventional jet fuels,  respectively.  This  increase  in  thrust  increases  the  range  of  the aircraft by approximately 20% and 11% compared to the JET-A1 and kerosene-gasoline  conventional  jet  fuels,  respectively.  In  addition,  as previously  discussed,  the  temperature  of  the  flue  gases  is  within  the material limits of the turbine blades used in the CFM56 -7B turbofan engine (i.e., below the melting temperature of titanium). However, there are major difficulties associated with adopting CH4 as an alternative to conventional jet fuels. Amongst these difficulties include liquefying CH4, which naturally has a vapor phase at standard temperature and pressure.

For the NH3-H2  fuel blend, it is clear that the adoption of this fuel blend to the aviation industry is not expected in the near future because of its relatively low performance compared to conventional jet fuels. The NH3-H2  fuel blend can provide only 25% and 21% of the thrust that would be generated by the JET-A1 and kerosene-gasoline conventional jet fuels, respectively (Fig. 16). This reduction in thrust limits the range of an aircraft, reducing it to 50% and 46% compared to the JET-A1 and kerosene-gasoline conventional jet fuels, respectively (Fig. 18).

A similar low performance in thrust and range, however, slightly higher than the NH3-H2 fuel blend, was shown by ethanol with only 41% and  34%  of  the  thrust  that  would  be  generated  by  the  JET-A1  and

A.I. Amhamed et al.

[IMAGE REMOVED]

Fig. 17. ω alt , conv , the ratio of thrust produced by alternative fuels (CH4, NH3(70%)-H2(30%), biofuel (from vegetable source), n-butanol and ethanol) to the thrust produced by conventional fuels (Kerosene-gasoline and JET-A1) using the CFM56-7B turbofan engine under the operating conditions specified in Table 8.

Fig. 18. α alt , conv , the ratio of range available using the alternative fuel ( Ralt ) to the range available using the conventional fuels ( Rconv ) using the CFM56-7B turbofan engine under the operating conditions specified in Table 8.

[IMAGE REMOVED]

Fig. 19. Heat capacities ( cp and cv ) and heat capacity ratio ( cp / cv ) for the combustion flue gases of CH4, NH3(70%)-H2(30%), Jet fuel (Kerosene (30%)-gasoline (70%)), JET-A1, biofuel (from vegetable source), n-butanol and ethanol.

[IMAGE REMOVED]

kerosene-gasoline  conventional  jet  fuels,  respectively  (Fig.  16).  The corresponding α ethanolt , JET GLYPH&lt;0&gt; A 1, and α ethanolt , kerosene GLYPH&lt;0&gt; gasoline are 64% and 59%, respectively.

Biofuel and n-butanol both appear to have good potentials to replace conventional fuels of their relatively comparable thrust and range performance compared to conventional fuels. For the biofuel blend, the range of an aircraft would be reduced by only 15% compared to the JET-

A1 conventional fuel (Fig. 18). However, the reduction in range is higher compared to the kerosene-gasoline fuel blends (32% of range reduction). Similarly, For n-butanol, the range of an aircraft would be reduced by only  16%  and  33%  compared  to  the  JET-A1  and  kerosene-gasoline conventional fuel (Fig. 18).

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

A.I. Amhamed et al.

## 9.6. Heat capacities of the combustion flue gases

Fig. 18 shows the heat capacities ( cp and cv ) and heat capacity ratio ( cp / cv ) for combustion flue gases. The performance of a turbomachine is a  function  of  four  nondimensional  parameters:  appropriately  nondimensionalized, speed and flow parameters, the Reynolds number, and the heat capacity ratio. In a couple of studies (Mathieu and Dechamps, 1994;  Jackson  et  al.,  2000;  Jeong  et  al.,  2020),  it  was  shown  that matching the speed and flow parameters for a given turbine using two different working fluids will not result in the same pressure ratio and efficiency without ensuring similar cp / cv . As reported by the reference (Jeong et al., 2020), the pressure ratio, the choking mass flow rate, and the isentropic efficiency were all found to be significantly affected by changes in cp / cv . Therefore, it is crucial to obtain similar cp / cv to ensure a similar turbine performance without conducting major modifications. As  shown  in  Fig.  18,  while  combustion  flue  gases,  most  fuels  have demonstrated similar cp / cv to  the  jet  fuels,  NH3-H2,  and ethanol flue gases  have  shown  a  slightly  different cp / cv .  This  suggests  that  using NH3-H2  or ethanol is more likely to subject the currently adopted jet engines to changes in the turbine pressure ratio, the choking mass flow rate, and the isentropic efficiency (compared to the other fuels).

## 10. Discussion

Air transportation is a growing industry and has seen a sharp rise in both  fuel  consumption  and  cargo  loads.  One  of  the  contributors  to climate change is aircraft emissions, and have a significant effect on GHG emissions. Bio-jet fuels may provide a short- and medium-term contribution  to  minimising  the  volume  of  GHG  emission.  However, the development of alternative fuels necessitates the formation of new industries for the generation of renewable jet fuel, which requires significant investment. Although, a selection of sustainable aviation fuels may incorporate the  same materials  and manufacturing  processes  as biofuels  for  land  vehicles.  Considerations  based  on  engine  operating conditions, storage practices, environmental considerations, and safety considerations, must be accounted for when evaluating aviation biofuel use. Over the last several years, there has been successful attempts to address  these  considerations,  with  alternative  fuels  being  employed. HEFA and FT fuels have the ability to replace traditional jet and road fuels, which can be utilized without modification to tanks, pipelines, and pumps. For research and commercial purposes, the direct synthesis of aviation fuels from renewable biomass is of tremendous interest. Its poor fuel characteristics are the primary issue with biodiesel and bioalcohols as  aviation  fuels.  Options  for  aviation  biofuel  will  expand  as  these alternative fuels ' fuel characteristics improve. Also, expanding the use of biojet fuel in the aviation industry would need to simplify the manufacture of the current biofuels. Organizations like IATA and ICAO must collaborate with airline businesses and aircraft manufacturers in tandem with these advancements to lower CO2 emissions on commercial flights and promote greater use of alternative fuels in aviation. The problems with feedstock costs may be exacerbated by the usage of waste products from  various  feedstocks.  When  more  efficient  biofuel  production methods  are  created,  the  cost  of  production  falls,  incentives  are increased,  and  research  is  conducted,  sustainable  aviation  fuel  will become economically more viable.

Using current aircraft technologies, the power-to-liquid (PtL) route presents a workable alternative for changing the energy foundation of the aviation industry from fossil to renewable. PtL fuels have the ability to fulfill future demand and provide significant reductions in greenhouse gas emissions and resource requirements (land and water). It should be highlighted  that  in  order  to  address  aviation-induced  climate  consequences  from  things  like  high-altitude  and  black  carbon  emissions, additional  measures  are  needed  while  continuing  to  use  (alternative sustainable) jet fuels. Moreover, all essential technologies involved in the PtL fuel production route have already attained a level of technical

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

maturity that allows for process integration and industrial scale-up to go forward. The primary condition for large-scale adoption is a continuous decrease  in  the  cost  of  producing  renewable  hydrogen  from  water electrolysis driven by solar and wind energy. In order to lower the cost of electrolysis, there has been a sharp increase in the number of renewable electrolysis  projects  at  multi-MW  scale  due  to  increasing  interest  in different  power-to-x  programs.  Thus  far,  only  a  few  cutting-edge research  and  development  programs  with  modest  product  quantities have been able to further convert renewable hydrogen into PtL fuels in the kerosene range. The Fischer-Tropsch synthesis as liquefaction phase, which transforms syngas into hydrocarbon products, is one promising PtL alternative. Methanol may also be produced as a liquid intermediate product and then converted into other hydrocarbon fuels, such as jet fuel.

Table 9 provides a comparison of the major hydrogen production processes in terms of their advantages, disadvantages, and efficiency (Nikolaidis and Poullikkas, 2017).

Finally,  based  on  the  conducted  literature  review,  an  Aspen  plus model has been developed to estimate the fundamental properties of the combustion flue gases (namely; temperature, heat capacities ( cp and cv ), heat capacity ratio ( cp / cv )). In addition, the model has been developed to simulate the performance (thrust, power, and the corresponding aircraft range) of a CFM56 -7B turbofan engine using alternative fuels. The JETA1 and Kerosene (30%)-gasoline jet fuels have been used in this study as baseline  fuels  to  benchmark  the  performance  of  the  other  selected alternative  fuels  (CH4,  NH3(70%)-H2(30%),  biofuel  (from  vegetable source), n-butanol and ethanol).

All the selected alternative fuels have demonstrated relatively comparable  temperatures  to  the  JET-A1  Kerosene-gasoline  jet  fuels  (i.e., 1328.11 ℃ and 1459.89 ℃ , respectively). In fact, the temperatures of the combustion flue gases of all the other alternative fuels were lower than jet fuels (JET-A2 and Kerosene-gasoline), except for CH4. However, the temperature of the combustion flue gases of CH4  (1459.89 ℃ ) is less than  the  melting  point  of  titanium  (1668 ℃ )  which  is  used  in  the CFM56 -7B  turbine  blades  (ANON).  This  essentially  means  that  the turbine blades would most likely withstand the flue gas temperatures of the other alternative fuels without adjusting the currently adopted blade cooling method.

While combustion flue gases most fuels have demonstrated similar cp / cv to  the  jet  fuels,  NH3-H2,  and  ethanol  flue  gases  have  shown  a slightly different cp / cv .  This suggests that using NH3-H2  or ethanol is more likely to subject the currently adopted jet engines to changes in the turbine pressure ratio, the choking mass flow rate, and the isentropic efficiency (compared to the other fuels).

Compared to JET-A1 and kerosene-gasoline conventional jet fuels, CH4 fuel offers 45% and 22% higher thrust, respectively. Compared to the conventional jet fuels JET-A1 and kerosene-gasoline, the increase in thrust increases the aircraft ' s  range by approximately 20% and 11%, respectively. Additionally, as was previously mentioned, the temperature of the flue gases is within the CFM56 -7B turbofan engine ' s turbine blades ' material limits (i.e., below the melting temperature of titanium). Adopting CH4 as a substitute for traditional jet fuels, however, is fraught with significant challenges. One of these challenges is liquefying CH4, which by nature has a vapor phase at standard pressure and temperature. Because of its relatively poor performance in comparison to conventional jet fuels, it is obvious that the aviation industry is not likely to adopt the NH3-H2 fuel blend any time soon. Only 25% and 21% of the thrust  that  would  be  produced  by  the  JET-A1  and  kerosene-gasoline conventional  jet  fuels,  respectively,  can  be  produced  by  the  NH3-H2 fuel blend. When compared to JET-A1 and kerosene-gasoline conventional jet fuels, the aircraft ' s range is limited by this reduction in thrust, which lowers it to 50% and 46%, respectively. Ethanol demonstrated a similarly  poor  thrust  and  range  performance  but  with  a  marginally higher performance than the NH3-H2 fuel blend, with only 41% and 34% of  the  thrust  that  would  be  produced  by  the  JET-A1  and  kerosene-

A.I. Amhamed et al.

Table 9

Comparison of the major hydrogen production processes.

| Process                | Efficiency  (%)   | Major advantage                                                                                                                                                                                               | Major  disadvantages                                                                                                                                  |
|------------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Steam reforming        | 74 - 85           | Most advanced  technology and  infrastructure  currently in place                                                                                                                                             | dependency on fossil  fuels and the CO2  result.                                                                                                      |
| Partial oxidation      | 60 - 75           | Tested technologies  and infrastructure  currently in place                                                                                                                                                   | dependency on fossil  fuels and the CO2  result.                                                                                                      |
| Autothermal  reforming | 60 - 75           | Tested technologies  and infrastructure  currently in place                                                                                                                                                   | dependency on fossil  fuels and the CO2  result.                                                                                                      |
| CHs pyrolysis          | -                 | Reduced-step,  emission-free  process.                                                                                                                                                                        | dependency on fossil  fuels and the CO2  result.                                                                                                      |
| Biomass pyrolysis      | 35 - 50           | A plentiful,  inexpensive, and  CO2-neutral  feedstock                                                                                                                                                        | Tar formation,  changes in H2  concentration as a  result of feedstock  contaminants and  seasonal availability.                                      |
| Biomass  gasification  | -                 | A plentiful,  inexpensive, and  CO2-neutral  feedstock                                                                                                                                                        | Tar formation,  fluctuations in H2  content as a result of  feedstock  contaminants and                                                               |
| Bio-photolysis         | 10                | O2 is the sole  byproduct, CO2 is  consumed, and  operation occurs  under moderate  circumstances.                                                                                                            | seasonal availability  needs sunshine, has  poor H2 yields and  rates, needs a big  reactor capacity, is  sensitive to O2, and  is expensive in terms |
| Dark fermentation      | 60 - 80           | Simple, CO2-neutral,  capable of producing  H2 in the absence of  light, aids in trash  recycling, and has no  O2 constraint                                                                                  | of raw materials.  elimination of fatty  acids, poor yields  and rates of H2, low  efficiency of  conversion, and need  for a high reactor  capacity  |
| Photofermentation      | 0.1               | CO2-neutral, helps  with waste recycling,  and is suitable for a  variety of organic  wastes and  wastewaters                                                                                                 | needs sunshine, has  poor H2 yields and  rates, poor  conversion  efficiency, needs a  big reactor capacity,  and is sensitive to  O2.                |
| Electrolysis           | 40 - 60           | RES integration as an  electrical storage  option is facilitated  by the lack of  pollution from  renewable sources,  proven technology,  existing  infrastructure,  available feedstock,  and the sole waste | High capital  expenses and low  overall efficiency.                                                                                                   |
| Thermolysis            | 20 - 45           | being O2.  O2 is the sole  byproduct, and the  feedstock is  plentiful, clean, and  sustainable.                                                                                                              | Hazardous elements,  corrosive issues, and  expensive initial  investments                                                                            |
| Photo-electrolysis     | 0.06              | Oxygen is the only  byproduct, plentiful  feedstock, and  emission-free                                                                                                                                       | requires sunshine;  photocatalytic  material is  ineffective;  conversion efficiency  is poor.                                                        |

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

gasoline  conventional  jet  fuels,  respectively.  Due  to  their  relatively comparable thrust and range performance to conventional fuels, biofuel and n-butanol both seem to have good potentials to replace them. In comparison to JET-A1 conventional fuel, the range of an aircraft would only be 15% shorter with the biofuel blend. In contrast to kerosenegasoline  fuel  blends,  the  range  reduction  is  greater  (32%  of  range reduction). Similar to JET-A1, kerosene-gasoline, and conventional fuel, n-butanol would only reduce the range of an aircraft by 16% and 33%, respectively.

## 11. Conclusion

The literature review presented in this paper has led to the development of a model utilizing Aspen Plus for the estimation of combustion flue  gas  properties.  Comparing  the  temperatures  of  combustion  flue gases from alternative fuels with those of conventional jet fuel, such as Kerosene-Gasoline  blend  or  JET-A1,  is  crucial  to  avoid  substantial modifications  to  existing  power  plants.  The  alternative  fuels  under consideration, such as biodiesel, ethanol, n-butanol, 70% NH3- 30%H2, and CH4, exhibit comparable temperatures to JET-A1 Kerosene-gasoline jet fuels. The temperatures for JET-A1 kerosene-gasoline and alternative fuels are 1328.11 ℃ and 1459.89 ℃ , respectively. The NH3-H2 fuel blend demonstrates  significantly  reduced  thrust  generation  capabilities  in comparison to conventional jet fuels like JET-A1 and kerosene-gasoline, achieving only 25% and 21% of their respective thrust levels. The utilization of alternative jet fuels, such as JET-A1 and kerosene-gasoline, results  in  reduced  thrust,  which  consequently  restricts  the  aircraft ' s range. The reduction in thrust results in a decrease in range of 50% and 46% compared to conventional jet fuels. Ethanol exhibited marginally better  thrust  and  range  performance  compared  to  the  NH3-H2  fuel blend. The thrust produced by this alternative fuel was only 41% and 34% of that generated by conventional jet fuels JET-A1 and kerosenegasoline,  respectively.  Biofuel  and  n-butanol  show  promise  as  viable alternatives to conventional fuels due to their comparable thrust and range performance. Utilizing a biofuel blend in aircraft would lead to a 15% decrease in range when compared to the conventional JET-A1 fuel.

As a future study, the presented case provides preliminary indicators of the aircraft performance; however, it is recommended to utilize these indicators to propose an advanced aircraft design and specify the performance and aerodynamics when a biofuel blend is used as an alternative aviation fuel.

## CRediT authorship contribution statement

Abdulkarem  Amhamed: Conceptualization,  Funding  acquisition, Investigation,  Project  administration,  Validation,  Writing -review &amp; editing. Anwar  Hamdan  Al  Assaf: Investigation,  Methodology,  Resources, Writing -review &amp; editing. Laurent M. Le Page: Data curation, Formal analysis, Investigation, Writing -review &amp; editing. Odi Fawwaz Alrebei: Data curation, Formal analysis, Investigation,  Methodology, Resources, Software, Visualization, Writing -original draft.

## Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Data availability

Data will be made available on request.

## Acknowledgment

This publication was made possible by Hamad Bin Khalifa University (HBKU) Thematic grant. Grant number: HBKU-IN-VPR-TG-02 -01. The

A.I. Amhamed et al.

findings herein reflect the work and are solely the responsibility of the authors.

## References

- Aalrebei, Fawwaz, Odi, Hamdan Al Assaf, Anwar, Amhamed, Abdulkarem, Swaminathan, Nedunchezhian, Hewlett, Sally, 2022a. Ammonia-hydrogen-air gas turbine cycle and control analyses. Int. J. Hydrog. Energy 47 (13), 8603 -8620.
- Aalrebei, Fawwaz, Odi, Hamdan Al Assaf, Anwar, Amhamed, Abdulkarem, Swaminathan, Nedunchezhian, Hewlett, Sally, 2022b. Ammonia-hydrogen-air gas turbine cycle and control analyses. Int. J. Hydrog. Energy 47 (13), 8603 -8620.
- Abdullah, Muhammad-Azfar, Chew, Boon-Cheong, Hamid, Syaiful-Rizal, 2016. Benchmarking key success factors for the future green airline industry. " ProcediaSoc. Behav. Sci. 224, 246 -253.
- Abou-Shanab, Reda A.I., Hwang, Jae-Hoon, Cho, Yunchul, Min, Booki, Jeon, Byong-Hun, 2011. Characterization of microalgal species isolated from fresh water bodies as a potential source for biodiesel production. Appl. Energy 88 (10), 3300 -3306.
- Aleman-Ramirez, J.L., P ´ erez-Sari ˜ nana, B.Y., Torres-Arellano, S., Salda ˜ na-Trinidad, S., Longoria, Adriana, Sebastian, P.J., 2020. Bioethanol production from ataulfo mango supplemented with vermicompost leachate. Catal. Today 353, 173 -179.
- Alrebei, Odi Fawwaz, Amhamed, Abdulkarem I., El-Naas, Muftah H., Hayajnh, Mahmoud, Orabi, Yasmeen A., Fawaz, Ward, Al-tawaha, Ahmad S., Medina, Agustin Valera, 2022b. State of the art in separation processes for alternative working fluids in clean and efficient power generation. Separations 9 (1), 14.
- Alrebei, Odi Fawwaz, Bowen, Philip, Valera Medina, Agustin, 2020. Parametric study of various thermodynamic cycles for the use of unconventional blends. Energies 13 (18), 4656.
- Alrebei, Fawwaz, Odi, Amhamed, Abdulkarem I., El-Naas, Muftah H., Hayajnh, Mahmoud, Orabi, Yasmeen A., Fawaz, Ward, Al-tawaha, Ahmad S., Medina, Agustin Valera, 2022e. State of the art in separation processes for alternative working fluids in clean and efficient power generation. Separations 9 (1), 14.
- Alrebei, Fawwaz, Odi, Hamdan Al Assaf, Anwar, Al-Kuwari, Mohammad S., Amhamed, Abdulkarem, 2022a. Lightweight methane-air gas turbine controller and simulator. Energy Convers. Manag. X 15, 100242.
- Alrebei, Fawwaz, Odi, Hamdan Al Assaf, Anwar, Al-Kuwari, Mohammad S., Amhamed, Abdulkarem, 2022d. Lightweight methane-air gas turbine controller and simulator. Energy Convers. Manag. X 15, 100242.
- Alrebei, Odi Fawwaz, Le Page, Laurent M., Hewlett, Sally, Bicer, Yusuf, Amhamed, Abdulkarem, 2022a. Numerical investigation of a first-stage stator turbine blade subjected to NH3 -H2/air combustion flue gases. Int. J. Hydrog. Energy 47 (78), 33479 -33497.
- Alrebei, Odi Fawwaz, Le Page, Laurent M., Hewlett, Sally, Bicer, Yusuf, Amhamed, Abdulkarem, 2022c. Numerical investigation of a first-stage stator turbine blade subjected to NH3 -H2/air combustion flue gases. Int. J. Hydrog. Energy 47 (78), 33479 -33497.
- Alrebei, Odi Fawwaz, Le Page, Laurent M., Mckay, Gordon, El-Naas, Muftah H., Amhamed, Abdulkarem I., 2023. Recalibration of carbon-free NH3/H2 fuel blend process: qatar ' s roadmap for blue ammonia. Int. J. Hydrog. Energy.
- Alrebei, Odi Fawwaz, Obeidat, Bushra, Al-Radaideh, Tamer, Le Page, Laurent M., Hewlett, Sally, Al Assaf, Anwar H., Amhamed, Abdulkarem I., 2022a. Quantifying CO2 emissions and energy production from power plants to run HVAC systems in ASHRAE-based buildings. Energies 15 (23), 8813.
- Alrebei, Odi Fawwaz Awad. "Carbon dioxide-Argon-Steam Oxyfuel (CARSOXY) Gas Turbines." PhD diss., Cardiff University, 2019a.
- Alrebei, Odi Fawwaz Awad. "Carbon dioxide-Argon-Steam Oxyfuel (CARSOXY) Gas Turbines." PhD diss., Cardiff University, 2019b.
- Amhamed, Abdulkarem I., Shuibul Qarnain, Syed, Hewlett, Sally, Sodiq, Ahmed, Abdellatif, Yasser, Isaifan, Rima J., Alrebei, Odi Fawwaz, 2022a. Ammonia production plants -a review. Fuels 3 (3), 408 -435.
- Amhamed, Abdulkarem I., Shuibul Qarnain, Syed, Hewlett, Sally, Sodiq, Ahmed, Abdellatif, Yasser, Isaifan, Rima J., Alrebei, Odi Fawwaz, 2022b. Ammonia production plants -a review. Fuels 3 (3), 408 -435.
- Anand, Mohit, Farooqui, Saleem Akthar, Kumar, Rakesh, Joshi, Rakesh, Kumar, Rohit, Sibi, Malayil Gopalan, Singh, Hari, Kumar Sinha, Anil, 2016. Optimizing renewable oil hydrocracking conditions for aviation bio-kerosene production. Fuel Process. Technol. 151, 50 -58.
- Anderson, D.M., Kottke, P.A., Fedorov, A.G., 2014. Thermodynamic analysis of hydrogen production via sorption -enhanced steam methane reforming in a new class of variable volume batch -membrane reactor. Int J. Hydrog. Energy 39, 17985 -17997. https://doi.org/10.1016/j.ijhydene.2014.03.127.
- ANON www.icao.int/Meetings/CAAF2/Documents/CAAF.2.WP.013.4.en.pdft.
- ANON https://fuelcellsworks.com/news/second-quarter-2017-results/ (accessed on Jan 26, 2023a).
- ANON https://www.umweltbundesamt.de/daten/energiebereitstellungverbrauch/ stromverbrauch (accessed on Jan. 19, 2023a).
- ANON www.worldbank.org/en/programs/gasflaringreduction (accessed on Jan. 19, 2023a).
- ANON www.velocys.com/press/nr/nr170630.php (accessed on Jan. 19, 2023b).
- ANON www.velocys.com/projects\_red\_rock.php (accessed on Jan. 19, 2023c).
- ANON http://soletair.fi (accessed on Jan. 19, 2023d).
- ANON http://carbonrecycling.is/vulcanol (accessed on Jan. 19, 2023e).
- ANON http://news.stenaline.co.uk/pressreleases/stena-line-launches-theworld-s-firstmethanol-ferry-1137516 (accessed on Jan. 19, 2023f).

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

- ANON www.climeworks.com/co2-capture-plants.html (accessed on Jan. 19, 2023g). ANON https://www.compositesworld.com/articles/3-d-preformed-composites-the-leapinto-leap.
- Aregawi, Mearg Alem. "Catalytic Screening for the Production of Jet Fuel from Palmitic Acid." (2022).
- ARSEN, Aijan. "IS A FLIGHT PLAN CORRECTLY ROUTED? CHALLENGES IN KYRGYZSTAN ' S CIVIL AVIATION STRATEGIC PLANNING." PhD diss., KDI School of Public Policy and Management, 2016.
- Avidan, A.A., 1988. Gasoline and distillate Fuels from Methanol. In: In Studies in Surface Science and Catalysis, vol. 36. Elsevier, pp. 307 -323.
- Aydin, H., Turan, O., Karakoc, T.H., Midilli, A., 2015. Exergetic sustainability indicators as a tool in commercial aircraft: a case study for a turbofan engine. Int J. Green. Energy 12, 28 -40.
- Bajwa, Dilpreet S., Peterson, Tyler, Sharma, Neeta, Shojaeiarani, Jamileh, Bajwa, Sreekala G., 2018. A review of densified solid biomass for energy production. Renew. Sustain. Energy Rev. 96, 296 -305.
- Barkhordarian, G., Klassen, T., Bormann, R., 2004. Effect of Nb2O5 content on hydrogen reaction kinetics of Mg. J. Alloy. Compounds 364, 242 -246.
- B ´ ealu, Zo ´ e. "Process Simulation and Optimization of Alternative Liquid Fuels Production A techno-economic assessment of the production of HEFA Jet Fuel." PhD diss., University of Kaiserslautern, 2017a.
- B ´ ealu, Zo ´ e. "Process Simulation and Optimization of Alternative Liquid Fuels Production A techno-economic assessment of the production of HEFA Jet Fuel." PhD diss., University of Kaiserslautern, 2017b.
- Beer, David L. ¨ ow, Schlüter, Teresa, Vinke, Kira, Farrell, Katharine N., HansJoachim, Schellnhuber, 2018. Transformationsfonds für die Nachhaltigkeitswende. Leviathan 46 (3), 309 -335.
- Bharadwaz, Datta, Y., Govinda Rao, B., Dharma Rao, V., Anusha, C., 2016. Improvement of biodiesel methanol blends performance in a variable compression ratio engine using response surface methodology. Alex. Eng. J. 55 (2), 1201 -1209.
- Bharath, Bhavin K., Arul Mozhi Selvan, V., 2021. Influence of higher alcohol additives in methanol -gasoline blends on the performance and emissions of an unmodified automotive SI engine: a review. Arab. J. Sci. Eng. 46, 7057 -7085.
- Broda, M., Manovic, V., Imtiaz, Q., Kierzkowska, A.M., Anthony, E.J., Müller, C.R., 2013. High -purity hydrogen via the sorption -enhanced steam methane reforming reaction over a synthetic CaO -based sorbent and a Ni catalyst. Environ. Sci. Technol. 47, 6007 -6014. https://doi.org/10.1021/es305113p.
- Broom, D.P., Kemali, M., Ross, D.K., 1999. Magnetic properties of commercial metal hydride battery materials. J. Alloy. Compounds 293 -295, 255 -9.
- Capa, A., García, R., Chen, D., Rubiera, F., Pevida, C., Gil, M.V., 2020. On the effect of biogas composition on the H2 production by sorption enhanced steam reforming (SESR). Renew. Energy 160, 575 -583. https://doi.org/10.1016/j. renene.2020.06.122.
- Carlsson, Lars, Fabricius, Niels, 2005. "From bintulu shell MDS to pearl GTL in qatar.". Gastech 2005, 1 -10.
- Carroll, James, Brazil, William, Howard, Michael, Denny, Eleanor, 2022. Imperfect emissions information during flight choices and the role of CO2 labelling. Renew. Sustain. Energy Rev. 165, 112508.
- Charitos, A., Rodríguez, N., Hawthorne, C., Alonso, M., Zieba, M., Arias, B., et al., 2011. EXperimental validation of the calcium looping CO2 capture process with two circulating fluidized bed carbonator reactors. Ind. Eng. Chem. Res. 50, 9685 -9695. https://doi.org/10.1021/ie200579f.
- Chattaraj, P.K., Bandaru, S., Mondal, S., 2011. Hydrogen storage in clatherate hydrates. J. Phys. Chem. A 115, 187 -193.
- Chen, Z., Grace, J.R., Lim, C.J., 2011. CO2 capture and hydrogen production in an integrated fluidized bed reformer -regenerator system. Ind. Eng. Chem. Res. 50, 4716 -4721. https://doi.org/10.1021/ie101360X.
- Ch ` eze, Benoît, Chevallier, Julien, 2012. and Pascal Gastineau. "Will technological progress be sufficient to effectively lead the air transport to a sustainable development in the mid-term (2025)?.". XII Bienn. Conf. Int. Soc. Ecol. Econ. (ISEE), Rio De. Jan., 16-19 Junho 2012 1 -36.
- Ch ` eze, Benoît, Chevallier, Julien, Gastineau, Pascal, 2013. Will technological progress be sufficient to stabilize CO2 emissions from air transport in the mid-term? Transp. Res. Part D: Transp. Environ. 18, 91 -96.
- Chiaramonti, David, Goumas, Theodor, 2019. Impacts on industrial-scale market deployment of advanced biofuels and recycled carbon fuels from the EU renewable energy directive II. Appl. Energy 251, 113351.
- Chisalita, D.A., Cormos, C.C., 2019. Techno -economic assessment of hydrogen production processes based on various natural gas chemical looping systems with carbon capture. Energy 181, 331 -344. https://doi.org/10.1016/j. energy.2019.05.179.
- Chouak, Mohamed, Cantin, Sebastien, Seers, Patrice, Garnier, François, 2022. Highfidelity CFD modeling of pollutant dispersion from aircraft auxiliary power units (APUs) at a realistic airport and the effects on airport air quality. J. Wind Eng. Ind. Aerodyn. 230, 105208.
- Christie, Simon, Lobo, Prem, Lee, David, Raper, David, 2017. "Gas turbine engine nonvolatile particulate matter mass emissions: correlation with smoke number for conventional and alternative fuel blends.". Environ. Sci. Technol. 51 (2), 988 -996.
- Chuck, Christopher J., Donnelly, Joseph, 2014. The compatibility of potential bioderived fuels with Jet A-1 aviation kerosene. Appl. Energy 118, 83 -91.
- Cilgin, Mehmet, Emin, Turan, Onder, 2018. "Entropy generation calculation of a turbofan engine: a case of CFM56-7B.". Int. J. Turbo Jet. -Engines 35 (3), 217 -227.
- Collier, Zachary A., Connelly, Elizabeth B., Polmateer, Thomas L., Lambert, James H., 2017. Value chain for next-generation biofuels: resilience and sustainability of the product life cycle. Environ. Syst. Decis. 37, 22 -33.

A.I. Amhamed et al.

- Dagaut, Philippe, Di ´ evart, Pascal, 2017. Combustion of synthetic jet fuels: naphthenic cut and blend with a gas-to-liquid (GtL) jet fuel. Proc. Combust. Inst. 36 (1), 433 -440.
- Daggett, David L., Robert, C. Hendricks, Rainer, Walther, Edwin, Corporan, 2008. Alternate Fuels for Use in Commercial Aircraft, No. E-16044-1.
- Das, Deepjyoti, Sharma, Somesh Kumar, Parti, Raman, Singh, Jagroop, 2016. Analyzing the effect of aviation infrastructure over aviation fuel consumption reduction. J. Air Transp. Manag. 57, 89 -100.
- Dedoussi, Irene C., Eastham, Sebastian D., Monier, Erwan, Barrett, Steven R.H., 2020. Premature mortality related to United States cross-state air pollution. Nature 578 (7794), 261 -265.
- Van Der, Giesen, Coen, Ren ´ e Kleijn, Gert, Jan Kramer, 2014. "Energy and climate impacts of producing synthetic hydrocarbon fuels from CO2.". Environ. Sci. Technol. 48 (12), 7111 -7121.
- Dessens, Olivier, K ¨ ohler, Marcus O., Rogers, Helen L., Jones, Rod L., Pyle, John A., 2014. Aviation and climate change. Transp. Policy 34, 14 -20.
- Dietrich, Ralph-Uwe, Daniel Helmut K ¨ onig, and Antje W ¨ orner. "Power-to-liquids: synthetic fuels from a sustainable pathway." (2015).
- Diglio, G., Hanak, D.P., Bareschino, P., Mancusi, E., Pepe, F., Montagnaro, F., et al., 2017. Techno -economic analysis of sorption -enhanced steam methane reforming in a fiXed bed reactor network integrated with fuel cell. J. Power Sources 364, 41 -51. https://doi.org/10.1016/j.jpowsour.2017.08.005.
- Dixit, Savita, Rehman, A., 2012. Linseed oil as a potential resource for bio-diesel: a review. Renew. Sustain. Energy Rev. 16 (7), 4415 -4421.
- Dodd, Tracey, Yengin, Duygu, 2021. Deadlock in sustainable aviation fuels: a multi-case analysis of agency. Transp. Res. Part D: Transp. Environ. 94, 102799.
- Dodson, Jago, Neil Sipe, and Anitra Nelson. "PLANNING AFTER PETROLEUM."
- Douven, Sigrid, Benkoussas, Hana, Font-Palma, Carolina, Leonard, Gregoire, 2019. "sources 19 Towards sustainable methanol from industrial CO2.". Transformations.
- Dudley, Bob. "BP statistical review of world energy 2018." Energy economic, Centre for energy economics research and policy. British Petroleum, Available via 〈 htt
- ps://www.bp.com/en/global/corporate/energy-economics/statistical-review-of-wo rld-energy/electricity.html 〉 5 (2018).
- Ebadi, Mohamad Javad, Gorji-Bandpy, Mofid, 2005. Exergetic analysis of gas turbine plants. Int. J. Exergy 2 (1), 31 -39.
- Edwards, James T., Linda M.Shafer, and James K. Klein. US Air Force hydroprocessed renewable jet (HRJ) fuel research. AIR FORCE RESEARCH LAB WRIGHTPATTERSON AFB OH PROPULSION DIRECTORATE/TURBINE ENGINE DIVISION, 2012.
- Eggmann, T., Othmer, K., 2001. Encyclopedia of Chemical Technology: Ammonia. John Wiley &amp; Sons Inc,, New York, NY.
- Ekici, Selçuk, Orhan, ˙ Ilkay, Karakoç, T.Hikmet, Hepbasli, Arif, 2020. Milestone of greening the flight path: alternative fuels. Sustain. Aviat.: Green. Flight Path 243 -253.
- Energy Information Administration (US), 2012. Annual Energy Outlook 2012: With Projections to 2035. Government Printing Office,.
- Falter, Christoph, Sizmann, Andreas, 2022. "Techno-Economic Analysis of Solar Thermochemical Fuel Production: Sensitivity and Uncertainty.". In: AIP Conference Proceedings, vol. 2445. AIP Publishing LLC,, 130003.
- Falter, Christoph, Valentin, Batteiger, Andreas, Sizmann, 2016. "Climate impact and economic feasibility of solar thermochemical jet fuel production.". Environ. Sci. Technol. 50 (1), 470 -477.
- Fan, L.-S., Zeng, L., Wang, W., Luo, S., 2012. Chemical looping processes for CO2 capture and carbonaceous fuel conversion -prospect and opportunity. Energy Environ. Sci. 5, 7254. https://doi.org/10.1039/c2ee03198a.
- Fawwaz Alrebei, Odi, Al-Doboon, Ali, Bowen, Philip, Valera Medina, Agustin, 2019a. CO2-Argon-Steam Oxy-Fuel production for (CARSOXY) gas turbines. Energies 12 (18), 3580.
- Fawwaz Alrebei, Odi, Al-Doboon, Ali, Bowen, Philip, Valera Medina, Agustin, 2019b. CO2-Argon-Steam Oxy-Fuel production for (CARSOXY) gas turbines. Energies 12 (18), 3580.
- Fawwaz Alrebei, Odi, Amhamed, Abdulkarem I., Mashruk, Syed, Bowen, Phil, Valera Medina, Agustin, 2022a. Planar laser-induced fluorescence and chemiluminescence analyses of CO2-argon-steam oxyfuel (CARSOXY) combustion. Energies 15 (1), 263.
- Fawwaz Alrebei, Odi, Amhamed, Abdulkarem I., Mashruk, Syed, Bowen, Phil, Valera Medina, Agustin, 2022b. Planar laser-induced fluorescence and chemiluminescence analyses of CO2-argon-steam oxyfuel (CARSOXY) combustion. Energies 15 (1), 263.
- Feibelman, P.J., 2005. Thoughts on starting the hydrogen economy. Phys. Today 58, 13 -14.
- Fellay, C., Dyson, P.J., Laurenczy, G., 2008. A viable hydrogen-storage system based on selective formic acid decomposition with a ruthenium catalyst. Angew. Chem. Int. Ed. 47, 3966 -3968.
- Fortier, Marie-Odile Payne. "Integrating spatial heterogeneity into sustainability assessments of biofuels from wastewater algae." PhD diss., University of Kansas, 2015.
- Furler, Philipp. "Solar thermochemical CO ₂ and H ₂ O splitting via ceria redox reactions." PhD diss., ETH Zurich, 2014.
- Fu, Jie, Yang, Cuiyue, Wu, Jianghua, Zhuang, Julia, Hou, Zhaoyin, Lu, Xiuyang, 2015. "Direct production of aviation fuels from microalgae lipids in water.". Fuel 139, 678 -683.
- García, R., Gil, M.V., Rubiera, F., Chen, D., Pevida, C., 2021. Renewable hydrogen production from biogas by sorption enhanced steam reforming (SESR): a parametric study. Energy 218, 119491. https://doi.org/10.1016/j.energy.2020.119491.
- Grasemann, M., Laurenczy, G., 2012. Formic acid as a hydrogen source -recent developments and future trends. Energy Environ. Sci. 5, 8171 -8181.

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

- Guo, Fang, Zhao, Jing, Lusi, A., Yang, Xiaoyi, 2016. Life cycle assessment of microalgaebased aviation fuel: Influence of lipid content with specific productivity and nitrogen nutrient effects. Bioresour. Technol. 221, 350 -357.
- Hamdan Al Assaf, Anwar, Amhamed, Abdulkarem, Fawwaz Alrebei, Odi, 2022a. State of the art in humidified gas turbine configurations. Energies 15 (24), 9527.
- Hamdan Al Assaf, Anwar, Amhamed, Abdulkarem, Fawwaz Alrebei, Odi, 2022b. State of the art in humidified gas turbine configurations. Energies 15 (24), 9527.
- Hamelinck, Carlo, Maarten Cuijpers, Matthias Spoettle, and Arno van den Bos. Biofuels for aviation . Utrecht, NL: Ecofys, 2013.
- Hammel, Debbie. "Aviation Biofuel Sustainability Scorecards." (2015).
- Hammel, Debbie. "Aviation Biofuel Sustainability Scorecards." (2013).
- Haydary, Juma, 2019. Chemical Process Design and Simulation: Aspen Plus and Aspen Hysys applications. John Wiley &amp; Sons,.
- Hileman, James I., Hsin Min Wong, David, Ortiz, Nathan, 2008b. Brown, Lourdes Maurice, and Mark Rumizen. "The feasibility and potential environmental benefits of alternative fuels for commercial aviation.". Proc. 26th Int. Congr. Aeronaut. Sci. 5 -8.
- Hileman, James I., Wong, Hsin Min, Ortiz, David, Brown, Nathan, Maurice, Lourdes, Rumizen, Mark, 2008a. "The feasibility and potential environmental benefits of alternative fuels for commercial aviation.". Proc. 26th Int. Congr. Aeronaut. Sci. 5 -8.
- Hong, Thong D., Soerawidjaja, Tatang H., Reksowardojo, Iman K., Fujita, Osamu, Duniani, Zarrah, Pham, Mai X., 2013. A study on developing aviation biofuel for the Tropics: production process -experimental and theoretical evaluation of their blends with fossil kerosene. Chem. Eng. Process. Process.Intensif. 74, 124 -130.
- Hsu, Hsin-Wei, Chang, Yu-Hsuan, Wang, Wei-Cheng, 2021. Techno-economic analysis of used cooking oil to jet fuel production under uncertainty through three-, two-, and one-step conversion processes. J. Clean. Prod. 289, 125778.
- Hu, Yu-Jie, Yang, Lishan, Cui, Hefu, Wang, Honglei, Li, Chengjiang, Tang, Bao-Jun, 2022a. Strategies to mitigate carbon emissions for sustainable aviation: a critical review from a life-cycle perspective. Sustain. Prod. Consum.
- Hu, Yu-Jie, Yang, Lishan, Cui, Hefu, Wang, Honglei, Li, Chengjiang, Tang, Bao-Jun, 2022b. Strategies to mitigate carbon emissions for sustainable aviation: a critical review from a life-cycle perspective. Sustain. Prod. Consum.
- Hu, Yu-Jie, Yang, Lishan, Cui, Hefu, Wang, Honglei, Li, Chengjiang, Tang, Bao-Jun, 2022c. Strategies to mitigate carbon emissions for sustainable aviation: a critical review from a life-cycle perspective. Sustain. Prod. Consum.
- Iniguez, J., Yildirim, T., 2004. Structure and hydrogen dynamics of pure and Ti-doped sodium alanate. Phys. Rev. B 70, 060101.
- Iruretagoyena, D., Hellgardt, K., Chadwick, D., 2018. Towards autothermal hydrogen production by sorption -enhanced water gas shift and methanol reforming: a thermodynamic analysis. Int J. Hydrog. Energy 43, 4211 -4222. https://doi.org/ 10.1016/j.ijhydene.2018.01.043.
- Jackson, J.B., Neto, A.C., Whellens, M.W., and Audus, H., 2000, ' Gas Turbine Performance Using Carbon Dioxide as Working Fluid in Closed Cycle Operation, ' ASME Paper No. 2000-GT-153.
- James, Brian, Whitney Colella, Jennie Moton, Genevieve Saur, and Todd Ramsden. PEM electrolysis H2A production case study documentation. No. NREL/TP-5400-61387. National Renewable Energy Lab.(NREL), Golden, CO (United States), 2013.
- Jeong, Yongju, Son, Seongmin, Cho, Seong Kuk, Baik, Seungjoon, Lee, Jeong Ik, 2020. Evaluation of supercritical CO2 compressor off-design performance prediction methods. Energy 213, 119071.
- Jering, Almut, Anne Klatt, Jan Seven, Knut Ehlers, Jens Guenther, Andreas Ostermeier, and Lars Moench. "Sustainable and resource-conserving utilization of global land areas and biomass; Globale Landflaechen und Biomasse nachhaltig und ressourcenschonend nutzen." (2012).
- Jiang, B., Dou, B., Wang, K., Song, Y., Chen, H., Zhang, C., et al., 2016. Hydrogen production from chemical looping steam reforming of glycerol by Ni based Al -MCM -41 oXygen carriers in a fiXed -bed reactor. Fuel 183, 170 -176. https://doi. org/10.1016/j.fuel.2016.06.061.
- Johnson, Judith Ugbeh, Carpenter, Mark, Williams, Colleen, Pons, Jean-François, McLaren, Dan, 2022. Complexities associated with nucleation of water and ice from jet fuel in aircraft fuel systems: a critical review. Fuel 310, 122329.
- De Jong, Sierk, Antonissen, Kay, Hoefnagels, Ric, Lonza, Laura, Wang, Michael, Faaij, Andr ´ e, Junginger, Martin, 2017. Life-cycle analysis of greenhouse gas emissions from renewable jet fuel production. Biotechnol. biofuels 10, 1 -18.
- Joo, J., 2008. Breakthroughs in hydrogen storage -formic acid as a sustainable storage material for hydrogen. ChemSusChem 1, 805 -808.
- Joubert, J.M., Cerny, R., Latroche, M., Guegan, A.P., Schmitt, B., 2006. Hydrogenation of LaNi5 studied by in situ synchrotron powder diffraction. Acta Mater. 54, 713 -719.
- Joubert, J.M., Latroche, M., Cerny, R., Guegan, A.P., Yvon, K., 2002a. Hydrogen cycling induced degradation in LaNi5 -type materials. J. Alloy. Compounds 330 -332, 208 -14.
- Joubert, J.M., Cerny, R., Latroche, M., Leroy, M., Guenee, L., Guegan, A.P., et al., 2002b. A structural study of the homogeinity domain of LaNi5. J. Solid State Chem. 166, 1 -6.
- Joubert, J.M., Latroche, M., Cerny, R., Bowman, R.C., Guegan, A.P., Yvon, K., 1999. Crystallographic study of LaNi5x Snx (0.2rxr0.5) compounds and their hydrides. J. Alloy. Compounds 293 -5, 124 -9.
- K Bharath, Bhavin, Arul, Mozhi Selvan V., 2020. Effect of ternary blends on the noise, vibration, and emission characteristics of an automotive spark ignition engine. Energy Sources, Part A: Recovery, Util. Environ. Eff. 1 -22.
- Kale, G.R., Kulkarni, B.D., Bharadwaj, K.V., 2013. Chemical looping reforming of ethanol for syngas generation: a theoretical investigation. Int J. Energy Res. 37, 645 -656. https://doi.org/10.1002/er.1958.
- Kallio, Pauli, P ´ asztor, Andr ´ as, Akhtar, M.Kalim, Jones, Patrik R., 2014. Renewable jet fuel. Curr. Opin. Biotechnol. 26, 50 -55.

A.I. Amhamed et al.

- Karimi, E., Forutan, H.R., Saidi, M., Rahimpour, M.R., Shariati, A., 2014. EXperimental study of chemical -looping reforming in a fiXed -bed reactor: performance investigation of different oXygen carriers on Al2O3 and TiO2 support. Energy Fuels 28, 2811 -2820. https://doi.org/10.1021/ef5003765.
- Karka, Paraskevi, Johnsson, Filip, Papadokonstantakis, Stavros, 2021. Perspectives for greening european fossil-fuel infrastructures through use of biomass: the case of liquid biofuels based on lignocellulosic resources. Front. Energy Res. 9, 636782.
- Klerke, A., Christensen, C.H., Norskovb, J.K., Vegge, T., 2008. Ammonia for hydrogen storage: challenges and opportunities. J. Mater. Chem. 18, 2304 -2310.
- K ¨ ohler, Jonathan, Walz, Rainer, Marscheder-Weidemann, Frank, Thedieck, Benjamin, 2014. Lead markets in 2nd generation biofuels for aviation: a comparison of Germany, Brazil and the USA. Environ. Innov. Soc. Transit. 10, 59 -76.
- K ¨ onig, Daniel H.. "Techno-¨ okonomische Prozessbewertung der Herstellung synthetischen Flugturbinentreibstoffes aus CO2 und H2." (2016).
- Koudis, George S., Hu, Simon J., Majumdar, Arnab, Jones, Roderic, Stettler, Marc E.J., 2017. Airport emissions reductions from reduced thrust takeoff operations. Transp. Res. Part D: Transp. Environ. 52, 15 -28.
- Kousoulidou, Marina, Lonza, Laura, 2016. Biofuels in aviation: fuel demand and CO2 emissions evolution in Europe toward 2030. Transp. Res. Part D: Transp. Environ. 46, 166 -181.
- Kroyan, Y., Wojcieszyk, M., Kaario, O., Larmi, M., 2022. Modeling the impact of sustainable aviation fuel properties on end-use performance and emissions in aircraft jet engines. Energy 255 , 124470.
- Kumar, Manish, Saha, Avijit, Deva, Prabhu, Karmakar, Srinibas, Reddy, V.Mahendra, 2018. "Combustion characteristics of potential alternative aviation fuels and Jet A-1 in a swirl-stabilized combustor.". 2nd Natl. Aero Propuls. Conf., Indian Inst. Technol. Kharagpur, Kharagpur, West Bengal, India.
- Lalvani, Isaac JoshuaRamesh, J., Parthasarathy, M., Dhinesh, B., Annamalai, K., 2016. Pooled effect of injection pressure and turbulence inducer piston on performance, combustion, and emission characteristics of a DI diesel engine powered with biodiesel blend. Ecotoxicol. Environ. Saf. 134, 336 -343.
- Lauber, Volkmar, Jacobsson, Staffan, 2016. The politics and economics of constructing, contesting and restricting socio-political space for renewables -the german renewable energy act. Environ. Innov. Soc. Transit. 18, 147 -163.
- Lee, Joosung, Mo, Jeonghoon, 2011. Analysis of technological innovation and environmental performance improvement in aviation sector. Int. J. Environ. Res. Public Health 8 (9), 3777 -3795.
- LeViness, Steve, A.L. Tonkovich, Kai Jarosch, Sean Fitzgerald, Bin Yang, and Jeff McDaniel. "Improved Fischer-Tropsch economics enabled by microchannel technology." White paper generated by Velocys (2011).
- Lima da Silva, A., Müller, I.L., 2011. Hydrogen production by sorption enhanced steam reforming of oXygenated hydrocarbons (ethanol, glycerol, n -butanol and methanol): thermodynamic modelling. Int J. Hydrog. Energy 36, 2057 -2075. https://doi.org/ 10.1016/j.ijhydene.2010.11.051.
- Lin, Yangfei, Zhang, Zhixiang, Li, Jie, Ye, Shaozhen, 2017. A Novel Multi-Criteria Decision Data Analysis System for Energy Conservation in Civil Aviation. 2017 International Conference on Green Informatics (ICGI). IEEE, pp. 169 -174.
- Liuzzi, Dalia, Fernandez, Ekain, Perez, Susana, Ipi ˜ nazar, Enrique, Arteche, Amaya, Fierro, Jos ´ e Luís G., Viviente, Jose Luis, Pacheco Tanaka, David Alfredo, Rojas, Sergio, 2022. Advances in membranes and membrane reactors for the FischerTropsch synthesis process for biofuel production. Rev. Chem. Eng. 38 (1), 55 -76.
- Liu, L., Li, Z., Wu, S., Li, D., Cai, N., 2021. Conversion characteristics of lignite and petroleum coke in chemical looping combustion coupled with an annular carbon stripper. Fuel Process Technol. 213, 106711 https://doi.org/10.1016/j. fuproc.2020.106711.
- Liu, Siyang, Zhu, Qingqing, Guan, Qingxin, He, Liangnian, Li, Wei, 2015. Bio-aviation fuel production from hydroprocessing castor oil promoted by the nickel-based bifunctional catalysts. Bioresour. Technol. 183, 93 -100.
- Lobo, Prem, Rye, Lucas, Williams, Paul I., Christie, Simon, Uryga-Bugajska, Ilona, Wilson, Christopher W., Donald, E.Hagen, et al., 2012. "Impact of alternative fuels on emissions characteristics of a gas turbine engine -part 1: gaseous and particulate matter emissions.". Environ. Sci. Technol. 46 (19), 10805 -10811.
- Lyngfelt, A., Leckner, B., 2015. A 1000 MWth boiler for chemical -looping combustion of solid fuels -discussion of design and costs. Appl. Energy 157, 475 -487. https://doi. org/10.1016/j.apenergy.2015.04.057.
- Lysikov, A.I., Trukhan, S.N., Okunev, A.G., 2008. Sorption enhanced hydrocarbons reforming for fuel cell powered generators. Int J. Hydrog. Energy 33, 3061 -3066. https://doi.org/10.1016/j.ijhydene.2008.03.041.
- Mair, W.Austyn, David, L.Birdsall, 1996. Aircraft performance, Vol. 5. Cambridge University Press,.
- Markowitsch, Christoph, Lehner, Markus, Maly, Markus, 2023. Evaluation of process structures and reactor technologies of an integrated power-to-liquid plant at a cement factory. J. CO2 Util. 70, 102449.
- Marrs, Gevan, Zamora-Cristales, Rene, Sessions, John, 2016. Forest biomass feedstock cost sensitivity to grinding parameters for bio-jet fuel production. Renew. Energy 99, 1082 -1091.
- Mathieu, Ph, and P. Dechamps. "Distelmans, Concepts and applications of CO2 gas turbines." Powergen Europe Conference, Ko ` Eln, Germany, 1994.
- McGlashan, N.R., 2010. The thermodynamics of chemical looping combustion applied to the hydrogen economy. Int J. Hydrog. Energy 35, 6465 -6474. https://doi.org/ 10.1016/j.ijhydene.2010.03.108.
- McGrath, John F., Goss, Kevin F., Brown, Mark W., Bartle, John R., Abadi, Amir, 2017. Aviation biofuel from integrated woody biomass in southern Australia. Wiley Interdiscip. Rev. Energy Environ. 6 (2), e221.
- Melikoglu, Mehmet, 2017. Modelling and forecasting the demand for jet fuel and biobased jet fuel in Turkey till 2023. Sustain. Energy Technol. Assess. 19, 17 -23.

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

- Michel, Johannes. "Work Package 5, D5. 2: Final Report on Technical Compatibility, Certification and Deployment." Work Package, CORE-JetFuel. Retrieved from 〈 https

://www.senasa.es/recursos/adobePDF/2018/pdf/core-jetfuel/5\_2GA\_605716\_

CORE-JetFuel\_Deliverable\_5.2\_Final%20\_Report\_on\_Technical\_Com.pdf

〉

(2016).

- Monteiro, Rodolpho R.C., dos Santos, Isabela A., Arcanjo, Maria R.A., Cavalcante Jr, C. ´ e lio L., de Luna, Francisco M.T., Fernandez-Lafuente, Roberto, Vieira, Rodrigo S., 2022. Production of jet biofuels by catalytic hydroprocessing of esters and fatty acids: a review. Catalysts 12 (2), 237.
- Morley, Chris. "Gaseq: a chemical equilibrium program for Windows." Ver. 0.79 (2005). Nair, Sujith, Paulose, Hanna, 2014. Emergence of green business models: the case of algae biofuel for aviation. Energy Policy 65, 175 -184.
- Nastasi, Benedetto, Lo Basso, Gianluigi, 2017. Power-to-gas integration in the transition towards future urban energy systems. Int. J. Hydrog. Energy 42 (38), 23933 -23951.
- Nghiem, Nhuan P., Nguyen, Chon M., Drapcho, Caye M., Walker, Terry H., 2013. "Sweet sorghum biorefinery for production of fuel ethanol and value-added co-products.". Biol. Eng. Trans. 6 (3), 143 -155.
- Ng, Kok Siew, Farooq, Danial, Yang, Aidong, 2021. Global biorenewable development strategies for sustainable aviation fuel production. Renew. Sustain. Energy Rev. 150, 111502.
- Nikla ß , Malte, Benjamin, L.ührs, Volker, Grewe, Dahlmann, Katrin, Luchkova, Tanja, Linke, Florian, Volker, Gollnick, 2019. Potential to reduce the climate impact of aviation by climate restricted airspaces. Transp. Policy 83, 102 -110.
- Nikolaidis, Pavlos, Poullikkas, Andreas, 2017. A comparative overview of hydrogen production processes. Renew. Sustain. Energy Rev. 67, 597 -611.
- Noor, Mohd, C.W., Noor, M.M., Mamat, R., 2018. Biodiesel as alternative fuel for marine diesel engine applications: a review. Renew. Sustain. Energy Rev. 94, 127 -142.
- Nykvist, Bj ¨ orn, Sprei, Frances, Nilsson, M.åns, 2019. Assessing the progress toward lower priced long range battery electric vehicles. Energy Policy 124, 144 -155.
- Onasch, Timothy B., Jayne, John T., Herndon, Scott, Worsnop, Douglas R., Miake-
- Lye, Richard C., Mortimer, I.Phil, Anderson, Bruce E., 2009. Chemical properties of aircraft engine particulate exhaust emissions. J. Propuls. Power 25 (5), 1121 -1137.
- Orimo, S., Fujii, H., 2001. Materials science of Mg -Ni-based new hydrides. Appl. Phys. A 72, 167 -186.
- Pachauri, S. "Renewables 2012 global status report." (2012).
- Pachauri, S. "Renewables 2012 global status report." (2016).
- Padfield, Gareth D., Craig A.Kluever, Trevor M. Young, Andrew J. Keane, Andr ´ as S ´ obester, James P. Scanlan, Pascual Marqu ´ es et al. "Aerospace Series."
- Pereira, S. ´ ergio Ramos, Fontes, T. ˆ ania, Coelho, Margarida C., 2014. Can hydrogen or natural gas be alternatives for aviation? -A life cycle assessment. Int. J. Hydrog. Energy 39 (25), 13266 -13275.
- Peters, Ralf, Wegener, Nils, Samsun, Remzi Can, Schorn, Felix, Riese, Julia, Grünewald, Marcus, Stolten, Detlef, 2022. A techno-economic assessment of fischer -tropsch fuels based on syngas from Co-electrolysis. Processes 10 (4), 699.
- Qi, ChaoRong, Jiang, HuanFeng, 2010. Histidine-catalyzed synthesis of cyclic carbonates in supercritical carbon dioxide. Sci. China Chem. 53, 1566 -1570.
- Rao, P.Venkateswara, 2013. The effects in performance and emissions of DI diesel engine using biodiesel (PPME)-blends as fuel. Asian J. Sci. Appl. Technol. 2 (2), 1 -4.

## Rapier, Robert. "Inside Shell ' s Bintulu GTL Plant." Energy Trends Insider (2010).

- Rathore, Dheeraj, Nizami, Abdul-Sattar, Singh, Anoop, Pant, Deepak, 2016. Key issues in estimating energy and greenhouse gas savings of biofuels: challenges and perspectives. Biofuel Res. J. 3 (2), 380 -393.
- Rathore, Dheeraj, Singh, Anoop, Dahiya, Divakar, Singh-Nee Nigam, Poonam, 2019. Sustainability of biohydrogen as fuel: present scenario and future perspective. AIMS Energy 7 (1), 1 -19.
- Ratnasari, Devy K., Yang, Weihong, Jo ¨ nsson, Pa ¨ r G., 2020. Catalytic pyrolysis of lignocellulosic biomass: the influence of the catalyst regeneration sequence on the composition of upgraded pyrolysis oils over a H-ZSM-5/Al-MCM-41 catalyst mixture. ACS Omega 5 (45), 28992 -29001.
- Reimer, Jeffrey J., Zheng, Xiaojuan, 2017. Economic analysis of an aviation bioenergy supply chain. Renew. Sustain. Energy Rev. 77, 945 -954.
- Reznicek, Evan P., Braun, Robert J., 2020. Reversible solid oxide cell systems for integration with natural gas pipeline and carbon capture infrastructure for grid energy management. Appl. Energy 259, 114118.

Rojo, Carolina, Vancassel, Xavier, Mirabel, Philippe, Ponche, J.-L., Garnier, François,

2015. Impact of alternative jet fuels on aircraft-induced aerosols. Fuel 144, 335

-

341.

- Rosen, Marc A., Koohi-Fayegh, Seama, 2017. Geothermal Energy: Sustainable Heating and Cooling Using the Ground. John Wiley &amp; Sons,.
- Russ, Daniela, 2019. "The world energy council as an archive for research on energy history.". J. Energy Hist. /Rev. D. ' Hist. De. L ' ´ energie 4, 1 -9.
- Saboori, Behnaz, Al-Mulali, Usama, Bin Baba, Maizan, Mohammed, Abdul Hakim, 2016. Oil-induced environmental Kuznets curve in organization of petroleum exporting countries (OPEC). Int. J. Green. Energy 13 (4), 408 -416.
- Sakintuna, B., Darkrim, F.L., Hirscher, M., 2007. Metal hydride materials for solid hydrogen storage: a review. Int J. Hydrog. Energy 32, 1121 -1140.
- Salvi, B.L., Subramanian, K.A., 2015. Sustainable development of road transportation sector using hydrogen energy system. Renew. Sustain. Energy Rev. 51, 1132 -1155.

Saravanamuttoo, Herbert I.H., Rogers, Gordon Frederick Crichton, Cohen, Henry, 2001.

Gas Turbine Theory. Pearson Education,.

- Sathiyamoorthi, R., Sankaranarayanan, G., 2017. The effects of using ethanol as additive on the combustion and emissions of a direct injection diesel engine fuelled with neat lemongrass oil-diesel fuel blend. Renew. Energy 101, 747 -756.
- Sato, T., Blomqvist, H., Noreus, D., 2003. Attempts to improve Mg2Ni hydrogen storage by aluminium addition. J. Alloy. Compounds 356 -357, 494 -6.
- Sch ¨ afer, Andreas W., Waitz, Ian A., 2014. Air transportation and the environment. Transp. Policy 34, 1 -4.

A.I. Amhamed et al.

- Schmidt, P., Weindorf, W., Roth, A., Batteiger, V., Riegel, F., 2016. "Power-to-Liquids, potentials and perspectives for the future supply of renewable aviation fuel (Background).". Ludwig-B ¨ olkow-Syst. GmbH.
- Schulz, R., Huot, R.J., Liang, G., Boily, S., Van Neste, A., 1999. Structure and hydrogen sorption properties of ball milled Mg dihydride. Mater. Sci. Forum 312 -314, 615 -622.
- Sidib ´ e, S.S., Blin, Jo ¨ el, Vaitilingom, Gilles, Azoumah, Yao, 2010. Use of crude filtered vegetable oil as a fuel in diesel engines state of the art: Literature review. Renew. Sustain. Energy Rev. 14 (9), 2748 -2759.
- SINGH, V.A.R.U.N.K.U.M.A.R.. "PERFORMANCE INVESTIGATION OF AN EGR BASED CRDI DIESEL ENGINE POWERED WITH BLENDS OF DIESEL AND SESAME OIL METHYL ESTER." PhD diss., 2020.
- Singh, Vedant, 2016. Perceptions of emission reduction potential in air transport: a structural equation modeling approach. Environ. Syst. Decis. 36 (4), 377 -403.
- Song, Chunshan, 2006. Global challenges and strategies for control, conversion and utilization of CO2 for sustainable development involving energy, catalysis, adsorption and chemical processing. Catal. Today 115 (1-4), 2 -32.
- Soria, Baledon, Monica, Trudel, Marcel, Kosoy, Nicol ´ as, 2022. Alternative jet fuels and climate geopolitics: what, why does it and who matters in the environmental policymaking process. Int. J. Sustain. Transp. 16 (6), 541 -557.
- Spence, Tyler B., Fanjoy, Richard O., Lu, Chien-tsung, Schreckengast, Stewart W., 2015. International standardization compliance in aviation. J. Air Transp. Manag. 49, 1 -8.
- Suchocki, Tomasz, Lampart, P., Kazimierski, P., Januszewicz, K., Gawron, B., 2021. Experimental investigation of performance and emission characteristics of a miniature gas turbine supplied by blends of kerosene and waste tyre pyrolysis oil. Energy 215, 119125.
- Symonds, R.T., Lu, D.Y., Hughes, R.W., Anthony, E.J., Macchi, A., 2009. CO2 capture from simulated syngas via cyclic carbonation/calcination for a naturally occurring limestone: pilot -plant testing. Ind. Eng. Chem. Res. 48, 8431 -8440. https://doi.org/ 10.1021/ie900645X.
- Tabak, S.A., Avidan, A.A., Krambeck, F.J., 1986. Production of synthetic gasoline and diesel fuel from nonpetroleum resources. Am. Chem. Soc. Div. Gas. Fuel Chem. Prepr. 31 (CONF-860425-).
- El Takriti, Sammy, Nikita Pavlenko, and Stephanie Searle. "Mitigating international aviation emissions." Rep ´ er ´ e ` a 〈 https://theicct.org/sites/default/files/publications/ Aviation-Alt 〉 (2017).
- Teichmann, D., Arlt, W., Wasserscheid, P., Freymann, R., 2011. A future energy supply based on liquid organic hydrogen carriers (LOHC). Energy Environ. Sci. 4, 2767 -2773.
- Thomas G., Parks G. Potential roles of ammonia in a hydrogen economy. U.S. Department of Energy; 2006.
- Turner, Barry, 2010. International air transport association (IATA). Statesman ' S. Yearb. Polit. Cult. Econ. World 2011 45 -46.
- Vergini, Eleni S., Groumpos, Peter P., 2015. A Review on Zero Energy Buildings and Intelligent Systems. 2015 6th International Conference on Information, Intelligence, Systems and Applications (IISA). IEEE, pp. 1 -6.
- Walls, Laura Ellen, Rios-Solis, Leonardo, 2020. Sustainable production of microbial isoprenoid derived advanced biojet fuels using different generation feedstocks: a review. Front. Bioeng. Biotechnol. 8, 599560.
- Wang, K., Dou, B., Jiang, B., Song, Y., Zhang, C., Zhang, Q., et al., 2016b. Renewable hydrogen production from chemical looping steam reforming of ethanol using xCeNi/ SBA -15 oXygen carriers in a fiXed -bed reactor. Int J. Hydrog. Energy 41, 12899 -12909. https://doi.org/10.1016/j.ijhydene.2016.05.100.
- Wang, N., Perret, N., Foster, A., 2011a. Sustainable hydrogen production for fuel cells by steam reforming of ethylene glycol: a consideration of reaction thermodynamics. Int J. Hydrog. Energy 36, 5932 -5940. https://doi.org/10.1016/j.ijhydene.2011.01.140.
- Wang, Y.N., Rodrigues, A.E., 2005. Hydrogen production from steam methane reforming coupled with in situ CO2 capture: conceptual parametric study. Fuel 84, 1778 -1789. https://doi.org/10.1016/j.fuel.2005.04.005.

GLYPH&lt;0&gt;-GLYPH&lt;0&gt;3GLYPH&lt;0&gt;(GLYPH&lt;0&gt;3GLYPH&lt;0&gt;7GLYPH&lt;0&gt;1

- Wang, Wei-Cheng, Ling Tao, Jennifer Markham, Yanan Zhang, Eric Tan, Liaw Batan, Ethan Warner, and Mary Biddy. Review of biojet fuel conversion technologies. No. NREL/TP-5100-66291. National Renewable Energy Lab.(NREL), Golden, CO (United States), 2016a.
- Wasiuk, Donata K., Khan, M.A.H., Shallcross, Dudley E., Lowenberg, Mark H., 2016. The impact of global aviation NOx emissions on tropospheric composition changes from 2005 to 2011. Atmos. Res. 178, 73 -83.
- Winchester, Niven, Malina, Robert, Staples, Mark D., Barrett, Steven R.H., 2015. The impact of advanced biofuels on aviation emissions and operations in the US.". Energy Econ. 49, 482 -491.

Wirth, Harry. "Aktuelle Fakten zur photovoltaik in Deutschland, fraunhofer ISE." (2017).

- Wise, M., Muratori, M., Kyle, P., 2017. Biojet fuels and emissions mitigation in aviation: an integrated assessment modeling analysis. Transp. Res Part D. 52, 244 -253.
- Wu, Xiaoping, Jiang, Peiwen, Jin, Feng, Liu, Junxu, Zhang, Yiheng, Zhu, Lijuan, Xia, Tongyan, Shao, Kuanliang, Wang, Tiejun, Li, Quanxin, 2017. Production of jet fuel range biofuels by catalytic transformation of triglycerides based oils. Fuel 188, 205 -211.
- Wu, S.F., Wang, L.L., 2010. Improvement of the stability of a ZrO2 -modified Ni -nano -CaO sorption complex catalyst for ReSER hydrogen production. Int J. Hydrog. Energy 35, 6518 -6524. https://doi.org/10.1016/j.ijhydene.2010.03.120.
- Yang, Zhibin, Kosir, Shane, Stachler, Robert, Shafer, Linda, Anderson, Carlie, Heyne, Joshua S., 2021. A GC × GC Tier α combustor operability prescreening method for sustainable aviation fuel candidates. Fuel 292, 120345.
- Ye, X., Wang, Y., Hopkins, R.C., Adams, M.W.W., Evans, B.R., Mielenz, J.R., et al., 2009. Spontaneous high-yield production of hydrogen from cellulosic materials and water catalyzed by enzyme cocktails. ChemSusChem 2, 149 -152.
- Yilmaz, Nadir, Atmanli, Alpaslan, 2017. Experimental assessment of a diesel engine fueled with diesel-biodiesel-1-pentanol blends. Fuel 191, 190 -197.
- Yilmaz, Nadir, Davis, Stephen M., 2022. Formation of polycyclic aromatic hydrocarbons and regulated emissions from biodiesel and n-butanol blends containing water. J. Hazard. Mater. 437, 129360.
- Yilmaz, Nadir, Vigil, Francisco M., Burl Donaldson, A., Darabseh, Tariq, 2014. Investigation of CI engine emissions in biodiesel -ethanol -diesel blends as a function of ethanol concentration. Fuel 115, 790 -793.
- Zaluska, A., Zaluski, L., Str ¨ omolsen, J.O., 1999. Nanocrystalline magnesium for hydrogen storage. J. Alloy. Compounds 288, 217 -225.
- Zhang, Libing, Butler, Terri L., Yang*, Bin, 2020a. "Recent trends, opportunities and challenges of sustainable aviation fuel.". Green. Energy Sustain. Strategies Glob. Ind. 85 -110.
- Zhang, Libing, Butler, Terri L., Yang*, Bin, 2020b. Recent trends, opportunities and challenges of sustainable aviation fuel. Green. Energy Sustain. Strategies Glob. Ind. 85 -110.
- Zhang, Hanfei, Desideri, Umberto, 2020. Techno-economic optimization of power-tomethanol with co-electrolysis of CO2 and H2O in solid-oxide electrolyzers. Energy 199, 117498.
- Zhang, Y.H.P., Evans, B.R., Mielenz, J.R., Hopkins, R.C., Adams, M.W.W., 2007. Highyield hydroge production from starch and water by a synthetic enzymsatic pathway. PLoS ONE 2, 1 -6.
- Zhang, Y.H., Percival, 2009. A sweet out-of-the-box solution to the hydrogen economy: is the sugar-powered car science fiction. Energy Environ. Sci. 2, 272 -282.
- Zhao, Xin. "A Comprehensive Analysis of Estimating Land Use Change Emissions Induced by Global Aviation Biofuels Production Using Economic Equilibrium Models." PhD diss., Purdue University, 2018.
- Zhevago, N.K., Glebov, V.I., 2007. Hydrogen storage in glass capillary arrays. Energy Convers. Manag. 48, 1554 -1559.
- Zhou, L., 2005. Progress and problems in hydrogen storing methods. Renew. Sustain. Energy Rev. 9, 395 -408.
- Zin, R.M., Lea -Langton, A., Dupont, V., Twigg, M.V., 2012. High hydrogen yield and purity from palm empty fruit bunch and pine pyrolysis oils. Int J. Hydrog. Energy 37, 10627 -10638. https://doi.org/10.1016/j.ijhydene.2012.04.064.