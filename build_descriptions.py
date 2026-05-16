"""
Merge per-text descriptions into lenses.json, then re-embed in index.html.

Descriptions are keyed by exact text title. User-provided wording is preserved
verbatim. Where the user did not supply a description, one is written from
canonical knowledge of the source text in the same structured format.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).parent
LENSES_JSON = HERE / "lenses.json"
INDEX_HTML = HERE / "index.html"


def desc(summary, key_facts=None, sections=None):
    d = {"summary": summary}
    if key_facts:
        d["key_facts"] = key_facts
    if sections:
        # sections: list of (heading_or_None, body) tuples
        d["sections"] = [
            ({"heading": h, "body": b} if h else {"body": b}) for h, b in sections
        ]
    return d


DESCRIPTIONS = {

    # ============ 1. GEOPOLITICAL ============
    "Imagined Communities": desc(
        "Imagined Communities: Reflections on the Origin and Spread of Nationalism is a 1983 book by political scientist Benedict Anderson. It is a foundational text in the study of nationalism, arguing that nations are socially constructed “imagined communities” formed through shared media, language, and historical narratives rather than inherent ethnic or territorial bonds.",
        key_facts=[
            "Author: Benedict Anderson",
            "First published: 1983 (Verso Books)",
            "Subject: Nationalism and identity formation",
            "Influence: Major work in political science, sociology, and cultural studies",
            "Updated edition: 1991, with expanded discussion of nationalism’s global evolution",
        ],
        sections=[
            ("Concept and argument", "Anderson’s central thesis is that a nation exists because people imagine themselves as part of a larger community of fellow members, most of whom they will never meet. This sense of unity, he argues, arose historically from cultural and technological shifts—especially print capitalism—that standardized languages and fostered collective consciousness. The book emphasizes that nationalism is a modern, historically contingent phenomenon rather than a natural expression of human identity."),
            ("Historical and theoretical context", "Drawing on examples from Europe, the Americas, and Southeast Asia, Anderson situates nationalism within the decline of dynastic empires and the rise of secular, print-based societies. His analysis challenges earlier views that saw nations as primordial or inevitable, linking national identity instead to political modernization, colonial experiences, and the spread of vernacular languages."),
            ("Reception and legacy", "Imagined Communities has been widely cited across disciplines, influencing scholars of history, anthropology, and literary studies. Its concepts of imagined identity and media’s role in community formation remain central to debates on globalization, transnationalism, and digital cultures. The book is considered one of the most important theoretical contributions to understanding nationalism in the late 20th century."),
        ],
    ),
    "The Revenge of Geography": desc(
        "The Revenge of Geography: What the Map Tells Us About Coming Conflicts and the Battle Against Fate is a 2012 nonfiction book by American foreign affairs analyst Robert D. Kaplan. It argues that geography—mountains, rivers, deserts, and resources—continues to shape global politics and constrain human ambitions despite technological advances and ideology.",
        key_facts=[
            "Author: Robert D. Kaplan",
            "Published: 2012 (Random House)",
            "Genre: Geopolitics, international relations",
            "Central theme: Enduring influence of geography on global power",
            "Notable idea: “Geography is destiny” reinterpreted for the 21st century",
        ],
        sections=[
            ("Geographic determinism and its legacy", "Kaplan reintroduces classical geopolitics to contemporary readers by reviving the work of early theorists such as Halford Mackinder, Nicholas Spykman, and Alfred Thayer Mahan. He contends that geography—location, terrain, and natural barriers—remains the most reliable predictor of national behavior. The book cautions policymakers against ignoring physical constraints in favor of purely ideological or economic explanations."),
            ("Structure and scope", "Kaplan divides the narrative by regions: Europe, the Middle East, South Asia, East Asia, and the Americas. Each section traces how landscapes influence state formation, borders, and strategic rivalries. For example, he links Russia’s vast plains to its insecurity, China’s coastal geography to its maritime ambitions, and the Middle East’s deserts to enduring fragmentation."),
            ("Critical reception and influence", "The book received mixed but substantial attention in policy and academic circles. Admirers praised its synthesis of history and geography in explaining current conflicts; critics saw it as deterministic, overlooking culture and agency. It has nonetheless become a common reference in strategic studies, influencing debates about power competition in Eurasia and the limits of globalization."),
            ("Continuing relevance", "A decade after publication, The Revenge of Geography remains cited in discussions of U.S.–China rivalry, Russia’s regional assertiveness, and the persistence of geopolitical constraints in an era of climate change and technological connectivity."),
        ],
    ),
    "Prisoners of Geography": desc(
        "Prisoners of Geography: Ten Maps That Tell You Everything You Need to Know About Global Politics is a 2015 nonfiction book by British journalist and broadcaster Tim Marshall. It explores how physical geography—mountains, rivers, deserts, and seas—shapes nations’ political decisions and international relations.",
        key_facts=[
            "Author: Tim Marshall",
            "Published: 2015 (Elliott & Thompson)",
            "Genre: Political geography, geopolitics, nonfiction",
            "Follow-up works: The Power of Geography (2021), The Future of Geography (2023)",
            "Notable format: Structured around ten world regions",
        ],
        sections=[
            ("Concept and themes", "Marshall argues that geography remains a defining force in global politics despite advances in technology and globalization. Each chapter examines a region—such as Russia, China, the United States, or the Middle East—showing how terrain, climate, and access to resources constrain leaders’ choices. The book emphasizes the enduring importance of natural borders and strategic chokepoints in understanding conflict and cooperation."),
            ("Structure and regions covered", "The book is organized around ten maps, each representing a major geopolitical theater: Russia, China, the United States, Western Europe, Africa, the Middle East, India and Pakistan, Korea and Japan, Latin America, and the Arctic. Through these case studies, Marshall links physical features like the Himalayas or Siberian plains to historical and modern power dynamics."),
            ("Reception and impact", "Prisoners of Geography became a bestseller and is widely used in schools and universities as an accessible introduction to geopolitics. Critics praised its clarity and engaging storytelling, though some noted its simplified treatment of complex political histories. The success of the book led to a children’s adaptation and a companion atlas."),
            ("Legacy", "Marshall’s approach popularized the idea that understanding geography is essential for interpreting international affairs. The book inspired sequels expanding on new global challenges—such as climate change and space geopolitics—continuing its focus on the physical factors shaping global power."),
        ],
    ),

    # ============ 2. TECHNOFEUDAL ============
    "Technofeudalism: What Killed Capitalism": desc(
        "Technofeudalism (2023) argues that global capitalism has given way to a new economic order dominated by Big Tech platforms that extract digital rents rather than traditional capitalist profits.",
        sections=[
            (None, "Varoufakis contends that the 2008 financial crisis and subsequent monetary expansion enabled the rise of “cloud capital”—digital platforms such as Amazon, Apple, Meta, and Alibaba. These corporations, he writes, no longer operate through competitive markets but through rent extraction, charging users and producers for access to their digital “fiefs.” In this framework, users become “cloud serfs,” producing data and attention value while platform owners function as modern feudal lords."),
            (None, "Written partly as a letter to the author’s late father, a lifelong communist, the book blends economic history, memoir, and political polemic. It traces capitalism’s evolution from the Industrial Revolution to the digital era, arguing that the privatization of the internet and the concentration of computational power have ended capitalism’s market-based logic. Varoufakis explores implications for democracy, inequality, and geopolitical conflict—especially a “new Cold War” between U.S. and Chinese “cloud fiefs.”"),
            (None, "Critics have described Technofeudalism as provocative and timely. The Guardian called it an “epochal, once-in-a-millennium shift” analysis, while The Washington Post praised its mix of memoir and economic theory. Publishers Weekly and Kirkus Reviews noted its accessible prose and sweeping historical perspective, though some reviewers debated whether capitalism is truly “dead” or merely transformed."),
            (None, "The book contributes to debates on surveillance capitalism and digital power, aligning with yet distinct from analyses by thinkers like Shoshana Zuboff. Varoufakis’s notion of technofeudalism reframes Big Tech’s dominance as a structural break in political economy—one that, he argues, demands a new form of collective, democratic control over digital infrastructure."),
        ],
    ),
    "Platform Capitalism": desc(
        "Platform Capitalism (2016) by Nick Srnicek argues that digital platforms reshape capitalism by creating new forms of value extraction and market dominance through data control and network effects.",
        sections=[
            (None, "The book situates itself in debates about post-industrial capitalism and the rise of the digital economy. Srnicek argues that following the 2008 financial crisis, corporations sought new profit models, leading to the expansion of data-driven business structures known as platforms. This shift represents a new stage of capitalist development rather than a departure from it."),
            (None, "Srnicek classifies platforms into categories—advertising, cloud, industrial, product, and lean platforms—to explain how each extracts and monetizes data. He contends that these firms benefit from network effects, leading to monopolistic or oligopolistic market outcomes. Data becomes the central commodity, enabling predictive analytics and targeted services that reinforce corporate power."),
            (None, "The book has been widely discussed in academic and policy circles for providing a clear theoretical framework to understand companies like Facebook and Uber. Scholars of digital labor, critical technology studies, and political economy often use it as a foundational text to describe “platform capitalism” as a distinct economic form."),
            (None, "Platform Capitalism remains influential in discussions of digital regulation, surveillance, and automation. It continues to inform analyses of how technological infrastructures shape work, inequality, and global competition in the twenty-first century."),
        ],
    ),
    "The Stack": desc(
        "The Stack: On Software and Sovereignty (2016) by Benjamin Bratton theorizes planetary-scale computation as a new architecture of sovereignty, mapping the global organisation of computation and its political, geographic, and ecological consequences.",
        sections=[
            (None, "Bratton’s central argument is that planetary-scale computation—cloud infrastructure, software platforms, user interfaces, and sensors—has formed a new political geography he calls The Stack. This “accidental megastructure” replaces traditional models of sovereignty and territory with a vertical order composed of interdependent layers: Earth, Cloud, City, Address, Interface, and User. Each layer represents both a technical infrastructure and a jurisdictional logic."),
            (None, "The book bridges architecture, computer science, geopolitics, and philosophy, reinterpreting how power operates in the digital age. It challenges notions of the internet as placeless and instead maps how computation reshapes governance and identity. Bratton’s model has influenced discussions in design theory, digital sovereignty, and critical geography."),
            (None, "The Stack has been praised for its ambitious scope and its attempt to provide a unified theory of digital infrastructure. Critics note its complexity but acknowledge its impact on contemporary debates about technology’s role in global order. It continues to inform scholarly discourse and Bratton’s subsequent work, including The Terraforming and The Revenge of the Real."),
        ],
    ),

    # ============ 3. POLITICAL ECONOMY ============
    "Capital": desc(
        "Marx’s Capital (Das Kapital, vol. I 1867) is a comprehensive critique of the capitalist mode of production, analyzing how economic value, labour, and capital interact to shape society and class relations.",
        sections=[
            (None, "Capital investigates capitalism as a dynamic system governed by what Marx termed the “laws of motion” of capital. It explores how surplus value—profit generated from workers’ unpaid labor—drives accumulation, competition, and crises. Marx’s analysis fuses philosophy, history, and economics to reveal the social relations underlying market exchange."),
            (None, "The work comprises three main volumes. Volume I (published during Marx’s lifetime) addresses the production of capital and the exploitation of labor. Volume II examines circulation and reproduction of capital, while Volume III, edited from Marx’s notes by Engels, discusses the formation of average profit rates and capitalist crises. Together they form the core of Marxist economics."),
            (None, "Marx’s Capital profoundly influenced political theory, economics, and sociology, forming the basis of Marxism and shaping socialist and communist movements worldwide. It remains central to critiques of industrial and post-industrial capitalism, inspiring thinkers from Vladimir Lenin to David Harvey. Its concepts—commodity fetishism, surplus value, and capital accumulation—continue to inform debates about labor, inequality, and economic crises."),
            (None, "Capital has been translated into most major languages, with notable English versions by Ben Fowkes and Samuel Moore. Scholars and activists still study it as a theoretical guide to understanding and transforming the capitalist economy."),
        ],
    ),
    "The Wealth of Networks": desc(
        "The Wealth of Networks: How Social Production Transforms Markets and Freedom (2006) by Yochai Benkler argues that the internet enables decentralised, collaborative creation of information and culture, challenging traditional market and industrial models of production.",
        sections=[
            (None, "Benkler argues that digital networks allow individuals to collaborate in producing knowledge, software, and media outside of conventional firms or markets. This “networked information economy” gives rise to new forms of nonmarket social production—such as open-source software, collaborative wikis, and user-generated content—that can rival industrial models in efficiency and innovation."),
            (None, "Drawing on economics, law, and communication theory, Benkler situates networked production within debates about information ownership and access. He contrasts the emerging commons-based approach with proprietary systems, suggesting that legal regimes and policy choices will determine whether digital networks enhance or constrain democratic freedoms."),
            (None, "The book became a foundational text in digital culture and information law studies. It influenced discussions on open-source software, intellectual property reform, and media policy. Scholars and policymakers have cited it to argue for open access, transparency, and participatory governance in the digital age."),
            (None, "Nearly two decades after publication, The Wealth of Networks remains widely referenced in debates on platform governance, commons-based peer production, and the balance between innovation and control online. Its open-access distribution embodied its own thesis: knowledge created and shared collaboratively can be a public good that strengthens democracy."),
        ],
    ),
    "Capitalist Realism": desc(
        "Capitalist Realism: Is There No Alternative? (2009) by Mark Fisher analyses how capitalism has come to dominate the collective imagination, presenting itself as the only viable political and economic system even amid crises such as the 2008 financial collapse.",
        sections=[
            (None, "Fisher defines “capitalist realism” as the widespread belief that capitalism is not only the dominant but the only feasible socio-economic order—summarized by the phrase “it is easier to imagine the end of the world than the end of capitalism.” Drawing on philosophy, politics, and pop culture (including films like Children of Men and The Bourne Identity), Fisher examines how neoliberal ideology permeates education, work, and media. He argues that this ideology constrains alternatives and fosters a sense of resignation and depression within society."),
            (None, "Since its release, Capitalist Realism has influenced academic and activist circles, becoming a touchstone for critiques of neoliberalism and contemporary culture. The book’s accessible style helped popularize complex ideas from Slavoj Žižek, Fredric Jameson, and others for a broader audience. Fisher’s insights continue to inform debates on post-2008 politics, digital culture, and the psychological effects of late capitalism."),
            (None, "A 2022 revised edition includes a foreword by Zoë Fisher, an introduction by Alex Niven, and an afterword by Tariq Goddard, reflecting on the book’s enduring relevance. Capitalist Realism remains central to understanding Fisher’s intellectual legacy, alongside his later works Ghosts of My Life and Postcapitalist Desire."),
        ],
    ),

    # ============ 4. POSTCOLONIAL (written from canonical knowledge) ============
    "Orientalism": desc(
        "Orientalism (1978) by Edward Said is a foundational work of postcolonial theory that critiques Western representations of the Middle East, Asia, and North Africa as a coherent imaginary geography produced to justify imperial domination.",
        key_facts=[
            "Author: Edward Said",
            "First published: 1978 (Pantheon Books)",
            "Field: Postcolonial studies, literary criticism, cultural theory",
            "Central concept: “Orientalism” as a discourse of power-knowledge",
            "Influence: Founding text of postcolonial studies",
        ],
        sections=[
            ("Concept and argument", "Said argues that “the Orient” is not a real place but a Western projection—a constellation of texts, paintings, scholarship, and policies through which Europe defined itself by contrast with an exoticized, irrational, and feminized Other. Drawing on Foucault’s notion of discourse and Gramsci’s hegemony, he shows that Orientalist knowledge and colonial power produced and reinforced one another."),
            ("Method and sources", "Said works across literature (Flaubert, Nerval, Kipling), academic scholarship, travel writing, and political documents to trace recurring tropes—the despotic ruler, the harem, the timeless village. He reads Orientalism as a coherent disciplinary tradition with its own conventions of authority, citation, and style."),
            ("Reception and legacy", "Orientalism reshaped the humanities, founding postcolonial studies and influencing fields from anthropology to art history. It has been criticized for essentializing “the West” and overstating the coherence of the discourse, but its core insight—that representation is never innocent of power—remains foundational. Said’s later work Culture and Imperialism (1993) extended the project to literature’s entanglement with empire."),
        ],
    ),
    "Can the Subaltern Speak?": desc(
        "Can the Subaltern Speak? (1988) is a landmark essay by Gayatri Chakravorty Spivak that asks whether the most marginalized subjects of colonial and postcolonial societies can be heard within the dominant frameworks that purport to represent them.",
        key_facts=[
            "Author: Gayatri Chakravorty Spivak",
            "First published: 1988, in Marxism and the Interpretation of Culture",
            "Field: Postcolonial theory, deconstruction, feminist theory",
            "Central concept: The “subaltern” cannot speak within hegemonic discourse",
            "Key case study: Widow self-immolation (sati) under British colonial rule",
        ],
        sections=[
            ("Concept and argument", "Spivak engages Marx, Foucault, Deleuze, and the Subaltern Studies historians to argue that even radical Western intellectuals tend to reinstate the sovereign subject they claim to critique. The “subaltern”—especially the colonized woman—is doubly silenced: by colonial power that speaks for her, and by indigenous patriarchy that claims to protect her."),
            ("Method", "Through a close reading of the British abolition of sati, Spivak shows how the woman is rendered an object of competing rescue narratives (“white men saving brown women from brown men”) and never the speaking subject of her own act. The essay weaves deconstruction with materialist critique to expose the limits of representation itself."),
            ("Reception and legacy", "The essay became one of the most cited works in postcolonial theory and continues to generate debate, including Spivak’s own revisions in A Critique of Postcolonial Reason (1999). Its argument remains a touchstone for scholarship on voice, testimony, and the ethics of speaking for others across asymmetries of power."),
        ],
    ),
    "The Location of Culture": desc(
        "The Location of Culture (1994) by Homi K. Bhabha collects influential essays on hybridity, mimicry, and the in-between spaces of colonial and postcolonial identity, arguing that cultural meaning is produced in the gaps between fixed positions.",
        key_facts=[
            "Author: Homi K. Bhabha",
            "First published: 1994 (Routledge)",
            "Field: Postcolonial theory, cultural studies",
            "Key concepts: Hybridity, mimicry, the “third space,” cultural translation",
            "Influence: Major reference in contemporary cultural and literary studies",
        ],
        sections=[
            ("Concept and argument", "Bhabha rejects binary models of colonizer/colonized and proposes that cultures are produced through ambivalent acts of repetition, mimicry, and negotiation. His “third space” names a zone of enunciation in which identities are continually translated and never coincide with themselves—undermining colonial claims to fixed authority."),
            ("Style and method", "Drawing on Lacan, Derrida, Fanon, and Said, Bhabha’s prose is famously dense, performing the slippages it theorizes. The essays move between literary close reading and theoretical synthesis, treating canonical texts (Conrad, Naipaul, Morrison) and historical archives as sites of cultural in-betweenness."),
            ("Reception and legacy", "The Location of Culture became a defining text of 1990s postcolonial theory and remains widely taught. Critics have charged it with abstracting away from material conditions, but its vocabulary of hybridity and the third space continues to shape work on diaspora, migration, and translation."),
        ],
    ),

    # ============ 5. DIASPORA ============
    "Diaspora": desc(
        "Diaspora is a 1997 essay collection by anthropologist James Clifford that explores how migration, identity, and cultural belonging are reshaped in a globalized world. The book is central to cultural and postcolonial studies for reframing diaspora as a dynamic, nonessentialist condition rather than a fixed historical experience.",
        sections=[
            (None, "Clifford challenges traditional notions of diaspora that focus on exile or return to a homeland. He examines diasporic communities as hybrid formations that maintain transnational connections while negotiating belonging in new contexts. The essays combine ethnographic analysis with theoretical reflection, highlighting how movement and displacement reshape modern identities."),
            (None, "The book’s central argument emphasizes that diasporas are not defined solely by trauma or nostalgia but by networks, adaptation, and cultural creativity. Clifford situates diasporic identities within broader patterns of globalization and postcolonial transformation, contrasting them with nationalist or essentialist models of culture."),
            (None, "Diaspora has become a foundational text in the study of mobility and identity, influencing anthropology, literary theory, and cultural geography. Scholars praise its synthesis of theory and ethnography and its role in expanding diaspora studies beyond Jewish and African frameworks to include diverse transnational experiences."),
            (None, "The work helped establish diaspora as a key analytical lens for understanding cultural globalization. Clifford’s approach continues to inform debates on migration, belonging, and cosmopolitanism, bridging anthropology and contemporary cultural theory."),
        ],
    ),
    "Cartographies of Diaspora": desc(
        "Cartographies of Diaspora: Contesting Identities is a 1996 scholarly book by sociologist Avtar Brah. It is a foundational text in cultural and diaspora studies, exploring how migration, identity, and belonging intersect within global power structures. The work is widely cited for introducing the influential concept of “diaspora space.”",
        sections=[
            (None, "Brah challenges conventional understandings of diaspora by framing it as both a condition of displacement and a site of cultural creation. Her central concept, diaspora space, emphasizes the intersection of those who migrate, those who stay, and their intertwined histories. This approach moves beyond notions of simple homeland–hostland dualities to examine the politics of location, belonging, and identity."),
            (None, "The book examines migration not only as a demographic process but as a lived, gendered, and racialized experience. It critiques essentialist notions of identity and highlights how class, gender, and race shape diasporic subjectivities. Brah draws on feminist and postcolonial frameworks to reveal how national and cultural boundaries are continually reconstituted through movement and memory."),
            (None, "Cartographies of Diaspora has become a cornerstone in studies of globalization, transnationalism, and multiculturalism. Its vocabulary—particularly “diaspora space”—is frequently used in discussions of hybrid identities and cultural negotiation. The text remains central in academic debates on belonging and intersectionality, influencing fields ranging from human geography to feminist theory."),
        ],
    ),

    # ============ 6. FEMINIST ============
    "Gender Trouble": desc(
        "Gender Trouble: Feminism and the Subversion of Identity is a 1990 book by philosopher and gender theorist Judith Butler. It is a foundational text in queer theory and post-structuralist feminism, introducing the influential concept of gender performativity and challenging essentialist understandings of gender identity.",
        sections=[
            (None, "Butler wrote Gender Trouble amid late 20th-century debates in feminism and post-structuralism, engaging thinkers like Michel Foucault, Simone de Beauvoir, and Jacques Derrida. The book critiques the notion of a stable female subject that underpins much feminist theory, arguing that categories such as “woman” are socially constructed through discourse and power relations."),
            (None, "At the book’s core is the concept of performativity, the idea that gender is not a fixed identity but an ongoing series of acts and expressions. Through repetition of culturally sanctioned behaviors—such as dress, speech, and gesture—individuals enact and reinforce gender norms. Butler distinguishes performativity from performance, emphasizing that the social scripts precede and shape individual expression."),
            (None, "Gender Trouble profoundly reshaped feminist and queer theory, providing a framework for understanding gender fluidity and identity politics. It helped catalyze the emergence of queer theory in the 1990s and remains a touchstone in academic and activist discussions on sexuality, embodiment, and social norms. Its arguments continue to influence cultural studies, sociology, and political philosophy."),
        ],
    ),
    "The Second Sex": desc(
        "The Second Sex is a landmark work of feminist philosophy by French existentialist Simone de Beauvoir, first published in 1949. The book offers an exhaustive analysis of women’s oppression throughout history, blending philosophy, sociology, biology, and literature to expose how women have been defined as the “Other” in a patriarchal society. It is widely regarded as one of the foundational texts of modern feminism.",
        sections=[
            (None, "Drawing on existentialism and phenomenology, de Beauvoir argues that womanhood is not a biological destiny but a social construct shaped by culture and ideology. The book examines myths of femininity, historical subordination, and women’s lived experiences, from childhood through old age. De Beauvoir critiques how institutions—from religion to family—reinforce male dominance and limit women’s agency."),
            (None, "The work is divided into two volumes: Facts and Myths and Lived Experience. The first dissects biological, psychoanalytic, and historical explanations for women’s subjugation; the second explores women’s everyday realities in marriage, motherhood, work, and sexuality. Throughout, de Beauvoir maintains that liberation requires women’s economic independence and active participation in shaping their own identity."),
            (None, "Upon publication, The Second Sex provoked controversy in postwar France but quickly became a touchstone for feminist thought worldwide. It influenced later writers such as Betty Friedan, Kate Millett, and Germaine Greer, and laid intellectual groundwork for second-wave feminism. Critics have debated its existential framework and universality, yet its insight into gender as a social construct remains central to feminist and philosophical discourse."),
            (None, "Recent translations restore sections omitted in earlier versions and refine philosophical terminology to reflect de Beauvoir’s intent. The unabridged edition by Constance Borde and Sheila Malovany-Chevallier (Penguin Random House, 2011) is widely used today for study and reference."),
        ],
    ),
    "Caliban and the Witch": desc(
        "Caliban and the Witch: Women, the Body and Primitive Accumulation is a 2004 book by Italian-American scholar Silvia Federici. It offers a feminist Marxist reinterpretation of the origins of capitalism, linking the European witch hunts and the control of women’s bodies to the emergence of modern capitalist social relations.",
        sections=[
            (None, "Federici situates the witch hunts of the 16th and 17th centuries within the broader transformation from feudalism to capitalism. She argues that the persecution of women—especially those knowledgeable about healing and reproduction—was not only religiously motivated but also an organized response to emerging capitalist needs. This “war against women,” she claims, was essential to creating disciplined labor and establishing patriarchal family structures that sustained capitalist accumulation."),
            (None, "Drawing an analogy to the enclosure of common lands, Federici introduces the concept of the “enclosure of the body.” She contends that capitalism privatized women’s reproductive capacity, imposing new social and legal controls over sexuality, childbirth, and domestic labor. This process rendered reproductive work—childbearing, childcare, and housework—unpaid and ideologically framed as natural female duty."),
            (None, "Since publication, Caliban and the Witch has become a foundational text in social reproduction theory and Marxist feminism. It has influenced feminist scholarship, decolonial theory, and global justice movements by exposing how gendered violence and economic exploitation intersect. While praised for its originality, it has also sparked debate among historians over the extent of deliberate capitalist strategy behind the witch hunts."),
            (None, "Federici’s framework resonates in analyses of neoliberalism, reproductive justice, and care work. Her thesis that capitalism continually relies on the unpaid labor and controlled bodies of women has informed current activism around wages for housework, gendered violence, and economic alternatives grounded in communal care."),
        ],
    ),

    # ============ 7. QUEER ============
    "Cruising Utopia": desc(
        "Cruising Utopia: The Then and There of Queer Futurity is a 2009 book by scholar José Esteban Muñoz. It is a foundational text in queer theory and performance studies that argues for imagining queerness as a horizon of potentiality rather than a fixed identity. The book has had lasting influence across cultural, literary, and political theory.",
        sections=[
            (None, "Muñoz positions Cruising Utopia within the lineage of critical theory, drawing on thinkers such as Ernst Bloch, Walter Benjamin, and Theodor Adorno. He argues against the “antiutopian turn” in late 20th-century queer studies that emphasized the negativity of the present, proposing instead that queerness should be seen as a mode of potentiality—something glimpsed in moments of performance, art, and collective hope."),
            (None, "The book is divided into chapters that blend theoretical writing, art criticism, and close readings of performance. Muñoz explores examples from visual and performance art, poetry, and activism to show how queer aesthetics generate glimpses of a better world. Central to his argument is the idea that queerness “is not yet here,” but remains a horizon that calls for imaginative labor."),
            (None, "Since its publication, Cruising Utopia has become a canonical text in queer and cultural studies, influencing a generation of scholars and activists. It has been widely discussed for reintroducing optimism, utopianism, and collective futurity into queer thought. The book continues to shape conversations around temporality, affect, and the politics of hope in contemporary theory."),
        ],
    ),
    "Epistemology of the Closet": desc(
        "Epistemology of the Closet is a 1990 book by literary theorist Eve Kosofsky Sedgwick. A landmark in queer theory and gender studies, it explores how Western culture’s treatment of homosexuality shapes modern understandings of knowledge, identity, and secrecy. Sedgwick’s analysis reframed sexuality as a central analytic category for literary and cultural criticism.",
        sections=[
            (None, "Sedgwick argues that modern Western thought is structured by a binary opposition between heterosexuality and homosexuality, a system she terms the “epistemology of the closet.” This framework shapes not only personal identities but also public discourse, literary representation, and political life. By examining how knowledge and ignorance about sexuality operate, she exposes the cultural mechanics of secrecy and disclosure."),
            (None, "Drawing on authors such as Marcel Proust, Henry James, and Oscar Wilde, Sedgwick demonstrates how literary texts both reflect and complicate social understandings of sexuality. Her readings reveal how coded desires and silences articulate the tension between visibility and concealment central to queer existence."),
            (None, "The book helped establish queer theory as a critical field by challenging essentialist and binary conceptions of sexual identity. It bridged poststructuralist theory, feminist thought, and gay and lesbian studies, influencing subsequent scholarship in cultural studies, psychoanalysis, and political theory."),
            (None, "Epistemology of the Closet remains a foundational reference for understanding how sexuality intersects with knowledge, language, and power. Its insights continue to inform debates on gender, queer visibility, and the politics of identity in academic and activist contexts."),
        ],
    ),

    # ============ 8. HISTORICAL ============
    "The Archaeology of Knowledge": desc(
        "The Archaeology of Knowledge (French: L’archéologie du savoir) is a 1969 work by French philosopher and historian Michel Foucault. It sets out his methodological framework for analyzing the history of ideas, especially as developed in his earlier works on science, medicine, and the human sciences.",
        sections=[
            (None, "The book represents a methodological turning point for Foucault. It clarifies the principles behind his earlier historical studies, such as The Birth of the Clinic and The Order of Things. Rather than tracing the evolution of ideas through individual authors or institutions, Foucault emphasizes the discursive formations that define what can be thought and said within a historical period."),
            (None, "Foucault’s “archaeology” examines the rules governing the production of knowledge. He replaces traditional intellectual history with an analysis of statements (énoncés) and the systems that structure them. These systems—what he calls “archives”—determine how disciplines like medicine, linguistics, or economics come to define truth and meaning. The book thereby critiques assumptions about continuity, authorship, and progress in intellectual history."),
            (None, "The Archaeology of Knowledge was initially challenging for many readers, given its abstract and self-referential style. However, it became a foundational text in critical theory, post-structuralism, and discourse analysis. It influenced scholars in history, cultural studies, and literary theory by shifting focus from ideas to the underlying conditions of possibility for knowledge itself."),
            (None, "The work stands as a methodological bridge in Foucault’s thought, connecting his “archaeological” phase to his later “genealogical” studies of power and subjectivity, such as Discipline and Punish and The History of Sexuality. It remains a key text for understanding how discourse structures human understanding across time."),
        ],
    ),
    "On the Uses and Disadvantages of History for Life": desc(
        "On the Uses and Disadvantages of History for Life (original German title Vom Nutzen und Nachteil der Historie für das Leben) is an 1874 essay by Friedrich Nietzsche, written as the second of his Untimely Meditations. It investigates how historical knowledge should serve human vitality and culture rather than burden them with excessive reflection and nostalgia.",
        sections=[
            (None, "Composed early in Nietzsche’s career, the essay responds to the rise of historicism in nineteenth-century Germany. Nietzsche argues that modern society suffers from a “historical fever,” overvaluing knowledge of the past at the expense of creative life. The work seeks to restore history’s role as a tool for human flourishing, rather than a substitute for it."),
            (None, "Nietzsche distinguishes three legitimate “uses” of history: monumental history, which celebrates great deeds and inspires action; antiquarian history, which preserves tradition and identity; and critical history, which judges and discards parts of the past. When properly balanced, these modes support life; when misused or excessive, they stifle spontaneity and growth. Nietzsche concludes that vitality requires the power both to remember and to forget, since living demands freedom from the oppressive weight of historical consciousness."),
            (None, "The essay anticipates Nietzsche’s later themes—particularly perspectivism, the critique of objectivity, and the tension between life and knowledge. It challenges the Hegelian view of historical necessity and proposes an unhistorical stance that values immediate experience. The work remains influential in cultural criticism, hermeneutics, and philosophy of history for its defense of creative forgetfulness and life-affirmation."),
            (None, "Modern readers encounter the text under several English titles—On the Advantage and Disadvantage of History for Life or On the Use and Abuse of History for Life—reflecting translational nuance. Scholars such as Anthony K. Jensen and Martin Heidegger have interpreted it as a key to Nietzsche’s evolving view of history and culture, bridging his classical philology and mature philosophy."),
        ],
    ),

    # ============ 9. FOLKLORISTICS ============
    "The Study of Folklore": desc(
        "The Study of Folklore is a 1965 academic anthology edited by American folklorist Alan Dundes. The volume compiles foundational essays defining and shaping folklore as a modern scholarly field, marking a major turning point in U.S. folklore studies by bringing together anthropological, literary, and psychological perspectives.",
        sections=[
            (None, "Dundes assembled The Study of Folklore to provide a core set of readings for university courses in folklore. At the time, folklore study was scattered across disciplines; this collection unified diverse methodologies under a single academic framework. It emphasized folklore as a systematic, comparative study of traditional expressive culture rather than a mere catalog of curiosities."),
            (None, "The anthology includes classic essays by leading mid-20th-century folklorists on definitions, genres (such as myth, legend, and joke), and methods of analysis. Contributors debated central concepts like “folk group” and “folk idea,” reflecting shifts toward performance and context-based interpretations that would dominate later decades."),
            (None, "The Study of Folklore became a standard teaching text and influenced the institutionalization of folklore programs across North America. Dundes’s editorial commentary and conceptual framing encouraged rigorous analytic and theoretical approaches, helping folklore gain recognition as an autonomous discipline within the social sciences and humanities."),
            (None, "The book’s influence persisted through updated companion volumes, notably Folklore Matters and The Study of Folklore in Literature and Culture, which extended its insights to literary and cultural studies. Today, the 1965 anthology remains a landmark reference for understanding how folklore emerged as a field of academic inquiry."),
        ],
    ),
    "Memes in Digital Culture": desc(
        "Memes in Digital Culture is a 2013 scholarly book by media researcher Limor Shifman, published by the MIT Press. It provides one of the first systematic frameworks for understanding internet memes as cultural and communicative phenomena, blending humor studies, media theory, and participatory culture research.",
        sections=[
            (None, "Shifman defines memes as “groups of digital items sharing common characteristics” that are created with awareness of one another and circulated online. The book distinguishes between memes as cultural artifacts and “viral” content, focusing on collective agency in digital communication rather than individual virality. It situates memes within broader theories of imitation and remix culture."),
            (None, "Drawing examples from popular platforms like YouTube and Twitter, Shifman analyzes genres such as image macros, political memes, and video parodies. She argues that memes function as tools of social participation, offering users a means to express identity, commentary, and critique within digital publics."),
            (None, "The book has become a foundational text in internet and media studies, frequently cited for its clear typology and accessible theoretical grounding. It bridges academic and popular perspectives, influencing discussions on digital communication, political discourse, and participatory culture in the age of networked media."),
            (None, "Critics praise Memes in Digital Culture for its balance of rigor and readability, calling it an essential introduction to meme scholarship. It remains widely taught in media and communication studies programs and continues to inform research on online expression, digital folklore, and the politics of humor."),
        ],
    ),

    # ============ 10. RELIGIOUS / LITURGICAL ============
    "The Sacred and the Profane": desc(
        "The Sacred and the Profane: The Nature of Religion is a 1957 work by Romanian historian of religion Mircea Eliade. The book explores how religious experience shapes human perception of reality, contrasting the sacred—spaces, times, and actions set apart and imbued with meaning—with the profane, the ordinary and secular. It remains a foundational text in the phenomenology of religion.",
        sections=[
            (None, "Eliade argues that religious humans, or homo religiosus, experience the world through hierophanies—manifestations of the sacred that reveal a deeper, transcendent reality. These manifestations establish “centers” and “axes” around which the religious life is oriented. The profane, in contrast, is characterized by homogeneity and lacks existential depth."),
            (None, "The book is organized into four main chapters: sacred space, sacred time, sacred nature, and the sacredness of human existence. Each explores how religious symbolism transforms ordinary experience into a reflection of cosmic order. Eliade examines examples from archaic religions, mythologies, and ritual behaviors to show continuities in human efforts to locate meaning within the cosmos."),
            (None, "The Sacred and the Profane became one of Eliade’s most widely read works, influencing the academic study of religion, anthropology, and cultural theory. Its dichotomy between sacred and profane has been debated by later scholars, some arguing it oversimplifies cultural differences or neglects power dynamics in religious life. Despite critique, it remains a touchstone for understanding how humans construct sacred worlds."),
            (None, "Eliade’s framework inspired later studies of myth, symbolism, and ritual, informing thinkers from Joseph Campbell to contemporary phenomenologists of religion. The book continues to be used in university courses on comparative religion and cultural history for its lucid synthesis of Eliade’s central ideas."),
        ],
    ),
    "Ritual Theory, Ritual Practice": desc(
        "Ritual Theory, Ritual Practice (1992) is a foundational work in the academic study of ritual by American scholar Catherine Bell. The book redefined how scholars understand ritual, moving away from static definitions toward an analysis of how rituals operate as strategies of power, meaning, and social negotiation.",
        sections=[
            (None, "Bell critiques earlier approaches that treated rituals as fixed cultural texts or symbolic systems. Drawing on practice theory—particularly the ideas of Pierre Bourdieu and Michel Foucault—she argues that rituals are not merely expressions of belief but practical activities that construct and negotiate power relations. Her concept of ritualization emphasizes how ritual actions differentiate themselves from ordinary behavior through strategic choices."),
            (None, "The book is divided into six chapters. It first surveys classical theories from scholars like Émile Durkheim and Victor Turner, then introduces Bell’s own framework. She explores how ritual practices shape social hierarchies and identities, using examples from various cultures. The final chapters propose that scholars focus on the dynamics of ritual activity rather than attempting universal definitions."),
            (None, "Ritual Theory, Ritual Practice is widely cited across religious studies, anthropology, and cultural theory. It marked a paradigmatic shift from “ritual as symbol” to “ritual as practice.” Bell’s ideas continue to influence analyses of embodied behavior, power, and performance in both religious and secular contexts. The book remains a cornerstone text for understanding how ritual functions as a lived, negotiated process rather than a codified form."),
        ],
    ),

    # ============ 11. SEMIOTIC ============
    "Mythologies": desc(
        "Mythologies is a 1957 collection of essays by French theorist Roland Barthes. Blending cultural criticism and semiotics, the book dissects everyday objects and media—from wrestling matches to advertisements—to reveal the ideological “myths” embedded in modern consumer culture. It remains a foundational text in 20th-century critical theory and cultural studies.",
        sections=[
            (None, "The book comprises two parts: a series of short essays analyzing aspects of post-war French life, and a concluding theoretical essay, “Myth Today.” In the first, Barthes interprets subjects such as professional wrestling, detergents, and the Citroën DS, showing how mass culture transforms history into nature—presenting social conventions as universal truths. “Myth Today” formalizes this analysis into a model of myth as a secondary semiological system built upon language."),
            (None, "Mythologies introduced semiotic methods to popular culture studies and shaped disciplines from media theory to anthropology. Its approach influenced later thinkers including Jean Baudrillard and Stuart Hall. The work’s exposure of ideological naturalization remains a key analytical tool for decoding political messaging and advertising in contemporary society."),
            (None, "English editions include the influential 1972 translation by Annette Lavers and the complete 2013 version translated by Richard Howard and Annette Lavers, restoring essays omitted from earlier editions. The latter, published by Hill and Wang, emphasizes the book’s continuing relevance to digital and globalized media culture."),
        ],
    ),
    "Course in General Linguistics": desc(
        "Course in General Linguistics is a foundational 1916 work in modern linguistics compiled from lectures by Swiss linguist Ferdinand de Saussure. Published posthumously by his students Charles Bally and Albert Sechehaye, it introduced key principles that reshaped language study and influenced the development of structuralism and semiotics across the humanities.",
        sections=[
            (None, "Saussure taught general linguistics at the University of Geneva from 1907 to 1911. After his death, notes taken by students were edited into Cours de linguistique générale. The resulting text unified disparate linguistic approaches and laid the groundwork for a scientific study of language as a structured system. Its posthumous compilation makes it both a record of lectures and a reconstruction of Saussure’s theoretical system."),
            (None, "The book’s central insight is that language is a system of signs in which each sign unites a signifier (sound pattern) and a signified (concept). Meaning arises from differences between signs, not from inherent reference to the world. Saussure distinguishes langue (the structured system of a language) from parole (individual speech acts), and promotes a synchronic approach to studying language structure alongside the traditional diachronic study of change."),
            (None, "Course in General Linguistics profoundly shaped 20th-century thought. It underpins structural linguistics and influenced scholars such as Claude Lévi-Strauss, Roland Barthes, Jacques Lacan, and Jacques Derrida. The concepts of structure and sign inspired fields from anthropology to literary theory, giving rise to semiotics, structuralism, and later post-structuralist critiques."),
            (None, "Modern readers commonly use the Bloomsbury Revelations edition translated by Roy Harris (2013) or Columbia University Press’s critical edition edited by Perry Meisel and Haun Saussy (2011). Both include contextual introductions and annotations situating Saussure within the history of ideas."),
        ],
    ),

    # ============ 12. VISUAL LANGUAGE ============
    "Ways of Seeing": desc(
        "Ways of Seeing is a 1972 book by English art critic, novelist, and painter John Berger. Adapted from his BBC television series of the same name, it explores how images are perceived in modern culture and challenges traditional assumptions about art, beauty, and power.",
        sections=[
            (None, "The book emerged as a written complement to the four-part BBC series, co-created by Berger with producer Mike Dibb. Both works sought to make art criticism accessible to a broader audience. Berger reframed art history through a Marxist and feminist lens, examining how ownership, gender, and class shape visual interpretation."),
            (None, "Berger contrasts “seeing” with “knowing,” arguing that our perception of images is influenced by context and ideology. He interrogates the “male gaze” in European oil painting, the commodification of art in capitalist society, and the shift from original artworks to mass-reproduced images. His analysis invites readers to question how meaning and value are constructed through visual representation."),
            (None, "Composed of seven short essays—three using only images—Ways of Seeing uses a collage-like format that mirrors its television origins. Its plain language and use of photographic reproductions were groundbreaking for art criticism, turning the book into a model of accessible visual analysis."),
            (None, "The work became a seminal text in visual culture studies and feminist art theory. It influenced later scholars such as Laura Mulvey and continues to shape discussions about media, advertising, and the politics of looking. Decades after publication, Ways of Seeing remains a cornerstone in understanding how art and power intersect in modern society."),
        ],
    ),
    "Understanding Comics": desc(
        "Understanding Comics: The Invisible Art is a 1993 nonfiction book by cartoonist Scott McCloud. It examines the medium of comics as a distinct art form, explaining how words and images interact to create meaning. The book is both a critical study and a visual demonstration, told entirely through the comics format itself.",
        sections=[
            (None, "McCloud presents his argument as a sequential-art essay in comic form, using a simplified avatar of himself to narrate. The book analyzes how visual symbols, panel transitions, time representation, and closure shape readers’ understanding of comics. This visual exposition mirrors the principles it explains, making the work both a critique and a live example of its subject."),
            (None, "Central ideas include the “iconic abstraction” of comic characters, the relationship between time and space on the page, and the reader’s mental participation in connecting panels—what McCloud calls closure. He also expands the definition of comics beyond genre or style, framing them as “juxtaposed pictorial and other images in deliberate sequence.”"),
            (None, "Understanding Comics is widely regarded as a foundational text in comics theory and media studies. It has been adopted in art schools, literature programs, and cultural studies curricula for its accessible yet rigorous analysis. Critics have praised its clarity and innovation in using the medium to explain itself, influencing both creators and scholars worldwide."),
            (None, "The book helped legitimize comics as a serious field of artistic and academic study. Its insights extend beyond graphic storytelling, informing visual communication, game design, and digital media. McCloud’s later works build on its framework to explore the evolution of comics in the digital age."),
        ],
    ),

    # ============ 13. INTERFACE ============
    "The Interface Effect": desc(
        "The Interface Effect is a 2012 critical theory book by media scholar Alexander R. Galloway. It examines how digital interfaces shape social, political, and aesthetic experience, arguing that interfaces are not neutral tools but active mediators that structure interaction, power, and meaning in networked culture.",
        sections=[
            (None, "Galloway expands the idea of the interface beyond screens and software to include all points of mediation between systems, users, and machines. Drawing from philosophy and media theory, he proposes that interfaces reveal deeper structures of control and communication. The book critiques the common view of interfaces as transparent layers, framing them instead as politically and aesthetically significant sites of negotiation."),
            (None, "Building on thinkers such as Gilles Deleuze, Félix Guattari, and Friedrich Kittler, Galloway situates the interface as a core concept for understanding contemporary media environments. He links the evolution of digital interfaces to broader questions of power, representation, and code, bridging technical media studies with continental philosophy."),
            (None, "The Interface Effect has been widely cited in digital humanities, media archaeology, and design theory. Scholars note its contribution to reframing the interface from a user-centered artifact to a site of ideological and material analysis. It remains a foundational text in discussions of digital mediation and the politics of software."),
        ],
    ),
    "Interface Culture": desc(
        "Interface Culture: How New Technology Transforms the Way We Create and Communicate is a 1997 nonfiction book by media theorist Steven Johnson. It examines the cultural and aesthetic implications of graphical user interfaces, arguing that digital design reshapes storytelling, creativity, and communication much as earlier media revolutions did.",
        sections=[
            (None, "Johnson wrote Interface Culture during the 1990s internet boom, when personal computing and the World Wide Web were rapidly redefining everyday media use. Drawing on literary theory and cultural history, he positions the computer interface as a new form of cultural expression, comparable to the book, the film screen, or television."),
            (None, "The book argues that digital interfaces are not neutral tools but interpretive layers that shape human thought and creativity. Johnson analyzes elements like windows, icons, and hyperlinks as metaphors guiding how people organize knowledge. He connects these visual conventions to earlier cultural shifts, from the Renaissance map to modernist montage."),
            (None, "Upon release, Interface Culture was praised for bridging technology writing and humanities scholarship, helping popularize the idea of “interface” as a cultural form rather than merely a technical feature. It remains frequently cited in digital media studies and design theory for its accessible synthesis of computing and cultural analysis."),
            (None, "The book anticipated debates about user experience, digital aesthetics, and the social implications of interface design that would dominate early 21st-century technology discourse. Johnson’s later works, such as Emergence and Everything Bad Is Good for You, further developed his interest in how complex systems and media environments influence human cognition."),
        ],
    ),

    # ============ 14. ALGORITHMIC ============
    "Algorithms of Oppression": desc(
        "Algorithms of Oppression: How Search Engines Reinforce Racism is a nonfiction book by Safiya Umoja Noble, first published by NYU Press in 2018. It examines how commercial search engines—especially Google—reproduce and amplify racism and sexism rather than offering neutral access to information.",
        sections=[
            (None, "Noble combines critical race theory, information studies, and feminist scholarship to show that search algorithms encode the priorities of their corporate owners. Through case studies—most famously the autocomplete results for “black girls”—she demonstrates how algorithmic outputs concentrate harm on women of colour while presenting themselves as objective."),
            (None, "The book traces how advertising-driven ranking, opaque proprietary systems, and the false neutrality of “relevance” combine to make search engines into engines of discrimination. Noble argues that this is not a bug to be patched but a structural feature of for-profit information platforms."),
            (None, "Algorithms of Oppression became a touchstone in algorithmic accountability research and policy debates around platform regulation. It is widely taught alongside work by Ruha Benjamin and Virginia Eubanks, and continues to anchor arguments for public-interest alternatives to corporate search infrastructure."),
        ],
    ),
    "Weapons of Math Destruction": desc(
        "Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy (2016) by mathematician Cathy O’Neil shows how opaque predictive models in domains like policing, hiring, education, and credit scale up existing inequalities under the banner of objectivity.",
        sections=[
            (None, "O’Neil defines a “WMD” as a model that is opaque, scaled, and damaging, with feedback loops that punish the same populations it misclassifies. She draws on her experience as a Wall Street quant and data scientist to dissect specific systems: recidivism risk scores, value-added teacher rankings, predatory advertising for for-profit colleges, and credit-driven employment screening."),
            (None, "The book’s argument is that mathematics laundered through software acquires an aura of fairness it has not earned. Models trained on historical data encode historical injustice; deployment at scale converts personal biases into systemic harm with no recourse. The reach of these tools, O’Neil insists, demands public audit and the right to contest algorithmic decisions."),
            (None, "Weapons of Math Destruction reached a popular audience and pushed algorithmic accountability into mainstream policy conversations. It is cited in regulatory proposals around algorithmic transparency in the EU and US, and remains a standard introduction to the social stakes of machine-learning systems."),
        ],
    ),

    # ============ 15. AFFECTIVE ============
    "The Cultural Politics of Emotion": desc(
        "The Cultural Politics of Emotion is a 2004 book by feminist scholar Sara Ahmed, exploring how emotions shape both individual identities and collective politics. The work has become influential in feminist theory, cultural studies, and affect studies for reframing emotion as a social and political practice rather than a private feeling.",
        key_facts=[
            "Author: Sara Ahmed",
            "First published: 2004 (Edinburgh University Press)",
            "Field: Feminist theory, cultural studies, affect theory",
            "Notable edition: 2nd edition (2014) with new preface",
            "Core concept: Emotions circulate and bind subjects to social norms",
        ],
        sections=[
            ("Concept and argument", "Ahmed argues that emotions are not simply internal psychological states but cultural forces that move between bodies, shaping relationships and social hierarchies. Emotions such as fear, hate, and love “stick” to certain bodies and objects, defining who belongs and who is excluded from the social body. This circulation of feeling is central to the production of collective identities such as nation, race, and gender."),
            ("Theoretical framework", "Drawing from phenomenology, feminist theory, and queer studies, Ahmed positions emotions as forms of contact that align individuals with communities. Influenced by thinkers like Judith Butler and Michel Foucault, she examines how affective economies sustain power structures, using case studies such as nationalism, multiculturalism, and the politics of hate."),
            ("Impact and reception", "The book has been widely cited for advancing “affect theory,” influencing disciplines from sociology to literary studies. It has been praised for its accessible yet rigorous prose and its political relevance, particularly in understanding emotional responses to diversity, migration, and public mourning in contemporary culture."),
        ],
    ),
    "Cruel Optimism": desc(
        "Cruel Optimism is a 2011 book by cultural theorist Lauren Berlant. It examines how attachments to seemingly positive ideals—such as success, freedom, or “the good life”—can actually impede individuals’ and societies’ flourishing under late capitalism. The work is a cornerstone of contemporary affect theory and cultural critique.",
        key_facts=[
            "Author: Lauren Berlant",
            "Published: 2011",
            "Publisher: Duke University Press",
            "Genre: Cultural theory / critical theory",
            "Central concept: Attachment to compromised ideals",
        ],
        sections=[
            ("Background and concept", "Berlant builds on the idea that optimism—the hope that life will align with our desires—is not always liberatory. A “cruel optimism” occurs when what one desires becomes an obstacle to one’s well-being. The book situates this paradox within post-1970s neoliberal economies, where traditional promises of stability and upward mobility falter but remain emotionally compelling."),
            ("Structure and themes", "The book unfolds through six essays blending cultural analysis, political theory, and readings of film, literature, and art. Berlant explores how everyday life becomes a site of slow crisis, where people sustain attachments to failing institutions and fantasies. Themes include precarity, affective labor, and the persistence of the “good life” narrative in media and politics."),
            ("Influence and reception", "Cruel Optimism has been widely influential in cultural studies, gender and sexuality studies, and political theory. It helped define the “affective turn” in the humanities, shifting focus toward emotions and attachments as political forces. Critics praise Berlant’s nuanced prose and ethical engagement, while noting its theoretical density."),
            ("Legacy", "Following its publication, Cruel Optimism became a touchstone for analyses of neoliberal affect and contemporary crisis—cited across disciplines from sociology to art criticism. Berlant’s articulation of “cruel optimism” continues to inform debates about resilience, burnout, and hope in precarious times."),
        ],
    ),

    # ============ 16. TRAUMA ============
    "Trauma and Recovery": desc(
        "Trauma and Recovery: The Aftermath of Violence—from Domestic Abuse to Political Terror is a 1992 nonfiction book by psychiatrist Judith Lewis Herman. It is a foundational text in trauma studies, linking personal experiences of abuse with larger patterns of social violence and offering a framework for psychological healing and justice.",
        key_facts=[
            "Author: Judith Lewis Herman",
            "Publication year: 1992 (Basic Books)",
            "Subject: Psychological trauma and recovery process",
            "Notable themes: Feminist perspective, political context of trauma, stages of healing",
            "Influence: Widely cited in clinical psychology and feminist theory",
        ],
        sections=[
            ("Background and context", "Herman wrote Trauma and Recovery amid growing awareness of post-traumatic stress disorder (PTSD) and feminist activism around domestic and sexual violence. Drawing parallels between survivors of intimate abuse and victims of war or political terror, she argued that trauma must be understood both individually and collectively, challenging the boundaries of psychiatry at the time."),
            ("The three stages of recovery", "Herman introduced a tripartite model that remains central to trauma therapy: establishing safety (creating physical and emotional security); remembrance and mourning (processing and integrating traumatic memories); and reconnection (restoring relationships and rebuilding a sense of purpose). This model reframed recovery as a social and political act, not merely a clinical one."),
            ("Reception and legacy", "Trauma and Recovery reshaped the understanding of trauma across psychology, social work, and public discourse. It helped legitimize survivors’ narratives, influenced trauma-informed care practices, and is still cited in research and activism concerning abuse, human rights, and restorative justice."),
            ("Ongoing relevance", "Decades after publication, the book remains a cornerstone for clinicians, educators, and advocates addressing the enduring impact of violence and the possibility of recovery through safety, truth-telling, and community."),
        ],
    ),
    "Regarding the Pain of Others": desc(
        "Regarding the Pain of Others is a 2003 essay collection by American writer and critic Susan Sontag. The book examines the representation of war, violence, and suffering in photography and other visual media, questioning how images shape public understanding and moral response. It is widely regarded as a major contribution to visual culture and ethics.",
        key_facts=[
            "Author: Susan Sontag",
            "Published: 2003 (Farrar, Straus and Giroux)",
            "Genre: Essay / Nonfiction",
            "Subject: War photography, representation, ethics",
            "Preceded by: On Photography (1977)",
        ],
        sections=[
            ("Background", "Sontag wrote Regarding the Pain of Others as a reconsideration of themes first explored in On Photography. Drawing on images from conflicts such as the Spanish Civil War, the Vietnam War, and the Bosnian conflict, she reflects on how war photographs both inform and distance viewers. The book emerged from the cultural context of early twenty-first-century media saturation and post–9/11 political discourse."),
            ("Themes and analysis", "Central to the work is the question of spectatorship: whether viewing images of atrocity fosters empathy or desensitization. Sontag critiques the idea that shock images alone can provoke moral action, arguing instead for sustained understanding of historical and political contexts. She also challenges simplistic notions of “compassion fatigue,” emphasizing the complexity of witnessing others’ pain through mediated forms."),
            ("Reception and legacy", "Upon release, the book was praised for its intellectual rigor and moral seriousness. Critics highlighted its nuanced treatment of photography’s ethical limits and its relevance to contemporary journalism. Regarding the Pain of Others remains a cornerstone text in media studies, photography theory, and moral philosophy, continuing to influence debates on visual ethics in the digital era."),
        ],
    ),

    # ============ 17. PROPAGANDA ============
    "Propaganda": desc(
        "Propaganda (1928) by Edward Bernays is a foundational and unapologetic manual for the engineering of public opinion. Bernays—often called the father of public relations—argues that the conscious manipulation of mass attitudes is a necessary feature of democratic society.",
        key_facts=[
            "Author: Edward Bernays",
            "First published: 1928 (Horace Liveright)",
            "Field: Public relations, mass communication, political theory",
            "Lineage: Nephew of Sigmund Freud; drew on psychoanalysis for mass persuasion",
            "Successor work: The Engineering of Consent (1947)",
        ],
        sections=[
            ("Concept and argument", "Bernays argues that modern mass societies cannot govern themselves by direct reason; instead, an “invisible government” of communicators, advertisers, and political consultants must shape public opinion through symbols, slogans, and orchestrated events. He treats propaganda as ethically neutral—a tool whose moral character depends on the user."),
            ("Methods", "Drawing on Freudian psychology and Walter Lippmann’s Public Opinion, Bernays describes techniques such as third-party endorsement, manufactured news events, and the use of social leaders as conduits for ideas. His case studies—from selling bacon to greasing the gears of corporate-political alliances—formed the practical template of 20th-century PR."),
            ("Reception and legacy", "Propaganda was controversial on publication and has only become more so. Read today, it functions as both a foundational PR textbook and a chilling exhibit in the prehistory of mass manipulation. It is essential context for understanding advertising, political communication, and platform-era influence operations."),
        ],
    ),
    "Manufacturing Consent": desc(
        "Manufacturing Consent: The Political Economy of the Mass Media (1988) by Edward S. Herman and Noam Chomsky proposes a “propaganda model” explaining how corporate media in formally democratic societies systematically produce coverage favourable to elite interests without overt censorship.",
        key_facts=[
            "Authors: Edward S. Herman and Noam Chomsky",
            "First published: 1988 (Pantheon Books)",
            "Field: Media criticism, political economy of communication",
            "Core framework: Five “filters” of media production",
            "Notable adaptation: 1992 documentary film by Mark Achbar and Peter Wintonick",
        ],
        sections=[
            ("Concept and argument", "Herman and Chomsky identify five filters through which news passes before reaching the public: ownership concentration, advertising as the primary revenue model, reliance on official sources, “flak” as a disciplinary mechanism, and a unifying ideological frame (originally anti-communism, later extended to other framings). The combined effect is a press that polices its own boundaries while appearing free."),
            ("Method and case studies", "The book pairs theoretical argument with extensive content analysis comparing US press coverage of comparable events in friendly versus adversarial states—e.g., the murders of Polish priest Jerzy Popiełuszko and Latin American clergy. The asymmetries are stark and form the empirical core of the propaganda model."),
            ("Reception and legacy", "Manufacturing Consent became a defining work of media criticism, influential among scholars, activists, and journalists—though largely sidelined within mainstream journalism schools. Its framework continues to be applied and contested in studies of cable news, digital platforms, and algorithmic amplification."),
        ],
    ),

    # ============ 18. MEMETIC EVOLUTION ============
    "The Selfish Gene": desc(
        "The Selfish Gene (1976) by evolutionary biologist Richard Dawkins is the book that popularized a gene-centred view of evolution and, in its final chapter, coined the term “meme” as a unit of cultural replication analogous to the gene.",
        key_facts=[
            "Author: Richard Dawkins",
            "First published: 1976 (Oxford University Press)",
            "Field: Evolutionary biology, popular science",
            "Coined term: “meme” (chapter 11)",
            "Notable later editions: 30th anniversary (2006) and 40th anniversary (2016)",
        ],
        sections=[
            ("Concept and argument", "Dawkins reframes natural selection by treating the gene—not the organism or the species—as the fundamental unit of selection. Bodies are vehicles built by genes to ensure their own replication. “Selfish” here is a technical, not moral, claim: genes that build organisms which leave more copies of themselves will dominate the gene pool."),
            ("The meme", "In the book’s final chapter, Dawkins extends the logic of selection to culture. A “meme” is a unit of cultural transmission—a tune, an idea, a fashion—that replicates by being copied between minds, with variation and differential success. The chapter is brief, almost tossed-off, but seeded a decades-long debate that culminated in the internet meme."),
            ("Reception and legacy", "The Selfish Gene is one of the most-cited popular science books of the 20th century, and remains controversial: critics charge that gene-centrism understates higher-level biological organization and that memetics is a metaphor stretched too far. Nonetheless, both the gene’s-eye view and the meme concept have permeated biology, philosophy of mind, and the vocabulary of digital culture."),
        ],
    ),

    # ============ 19. ANTHROPOLOGICAL ============
    "The Interpretation of Cultures": desc(
        "The Interpretation of Cultures (1973) by Clifford Geertz is a collection of essays that defined interpretive anthropology, proposing that cultures should be read as webs of meaning through “thick description.”",
        key_facts=[
            "Author: Clifford Geertz",
            "First published: 1973 (Basic Books)",
            "Field: Anthropology, interpretive social science",
            "Key concept: “Thick description”",
            "Famous essay: “Deep Play: Notes on the Balinese Cockfight”",
        ],
        sections=[
            ("Concept and argument", "Geertz argues that culture is not a behavioural pattern or set of laws but a system of symbols by which people make sense of their lives. The anthropologist’s task is interpretive: to render thick descriptions that locate behaviours within the local frameworks that give them meaning."),
            ("Method and exemplars", "The volume’s essays move between theoretical argument and ethnographic case studies—most famously the cockfight in Bali, read as a text about Balinese social hierarchy and masculinity. Geertz also stakes out positions against behaviourist and cognitivist reductions of culture."),
            ("Reception and legacy", "The Interpretation of Cultures shaped a generation of anthropologists and migrated into history, religious studies, and literary theory. Critics later pressed Geertz on whose interpretation gets to count and on the politics of representation—debates that fed into the reflexive turn of the 1980s—but his vocabulary remains foundational."),
        ],
    ),
    "Purity and Danger": desc(
        "Purity and Danger: An Analysis of Concepts of Pollution and Taboo (1966) by British anthropologist Mary Douglas argues that ideas of dirt, pollution, and taboo are systems for classifying the world—“matter out of place” that violates a culture’s symbolic order.",
        key_facts=[
            "Author: Mary Douglas",
            "First published: 1966 (Routledge & Kegan Paul)",
            "Field: Social anthropology",
            "Key idea: Dirt as “matter out of place”",
            "Famous case: Levitical dietary laws",
        ],
        sections=[
            ("Concept and argument", "Douglas contends that what societies call “dirty” or “unclean” reveals the contours of their classification systems. Pollution rules patrol boundaries between categories—between body and outside, between social roles, between sacred and profane. Anomalies that cross these boundaries provoke disgust and ritual responses."),
            ("Method", "The book’s most discussed chapter reads the food taboos of Leviticus as a system for maintaining categorical coherence rather than as arbitrary or hygienic rules. Douglas applies the same lens to a range of cases from the Lele of the Kasai to modern Western practices of cleanliness."),
            ("Reception and legacy", "Purity and Danger became foundational in symbolic anthropology, religious studies, and the sociology of risk. Its argument that disgust is a cognitive technology of classification is still drawn on in work on contamination, contagion, and digital moderation."),
        ],
    ),

    # ============ 20. SOCIOLOGICAL ============
    "The Presentation of Self in Everyday Life": desc(
        "The Presentation of Self in Everyday Life (1959) by Erving Goffman uses the metaphor of theatre to analyze face-to-face interaction, arguing that social life is a series of performances in which people manage the impressions others form of them.",
        key_facts=[
            "Author: Erving Goffman",
            "First published: 1956 (Edinburgh) / 1959 (Anchor)",
            "Field: Microsociology, symbolic interactionism",
            "Central metaphor: “Dramaturgy”—social life as theatre",
            "Key concepts: Front stage, back stage, impression management",
        ],
        sections=[
            ("Concept and argument", "Goffman treats every encounter as a performance with a “front stage” on which the actor presents a curated self and a “back stage” where the performance is rehearsed or relaxed. Social order depends on cooperative impression management; breakdowns reveal the work that ordinarily keeps interactions smooth."),
            ("Method", "The book draws on a wide and idiosyncratic range of sources—etiquette manuals, Goffman’s own fieldwork in the Shetland Islands, hotel staff routines, court protocols—to map the techniques by which selves are produced in interaction."),
            ("Reception and legacy", "The dramaturgical model permeated sociology and migrated into communication studies, organizational theory, and cultural criticism. It anticipates almost the entire vocabulary of digital self-presentation—profiles, feeds, status—though Goffman himself wrote before the technologies that would amplify his insights."),
        ],
    ),
    "Distinction": desc(
        "Distinction: A Social Critique of the Judgement of Taste (1979) by Pierre Bourdieu is a sweeping empirical and theoretical study of how aesthetic preferences reproduce class differences in modern France—and, by extension, in capitalist societies generally.",
        key_facts=[
            "Author: Pierre Bourdieu",
            "First published: 1979 (Les Éditions de Minuit)",
            "Field: Sociology of culture and class",
            "Key concepts: Cultural capital, habitus, the field, symbolic violence",
            "Empirical basis: Large-scale surveys of French taste",
        ],
        sections=[
            ("Concept and argument", "Bourdieu argues that taste is not personal idiosyncrasy but a class-specific disposition learned through upbringing and education. Choices about food, art, music, sport, and home decor function as markers that recognize and reproduce hierarchies. Cultural capital—familiarity with legitimate culture—operates alongside economic capital to secure social position."),
            ("Method", "The book draws on extensive surveys of French households in the 1960s–70s, cross-tabulating preferences with occupation, education, and family background. Bourdieu also develops a theoretical vocabulary—habitus, field, symbolic violence—that has had impact far beyond the original case."),
            ("Reception and legacy", "Distinction reshaped sociology of culture and continues to anchor work on inequality, education, and consumption. Its claims have been tested and qualified in other national contexts, but the basic insight—that aesthetics is a quiet engine of class reproduction—remains generative for studies of platform culture, lifestyle media, and online taste publics."),
        ],
    ),

    # ============ 21. DESIGNERLY ============
    "The Design of Everyday Things": desc(
        "The Design of Everyday Things (originally The Psychology of Everyday Things, 1988) by cognitive scientist Don Norman is a foundational text in usability and human-centred design, popularizing concepts like affordances, signifiers, mappings, and feedback.",
        key_facts=[
            "Author: Donald A. Norman",
            "First published: 1988 (as POET); revised 2013",
            "Field: Cognitive engineering, human-centred design",
            "Key concepts: Affordance, signifier, mapping, feedback, conceptual model",
            "Famous example: The “Norman door”",
        ],
        sections=[
            ("Concept and argument", "Norman argues that most user frustration is bad design, not user error. Well-designed objects communicate their use through visible affordances and signifiers and provide clear feedback when acted upon; poorly designed objects rely on instructions, memory, or labels to compensate for ambiguity."),
            ("Method and examples", "The book is organized around everyday objects—doors, stoves, light switches, faucets—whose flaws make general points about cognition, attention, and error. The 2013 revision broadens the frame to interaction design and complex systems."),
            ("Reception and legacy", "The Design of Everyday Things is the standard introductory text for designers, product managers, and HCI students. Its vocabulary has become the lingua franca of UX practice, and its argument that design is a moral activity—because it shapes what people can and cannot do—continues to inform debates about platforms, accessibility, and persuasive technology."),
        ],
    ),
    "Design as Art": desc(
        "Design as Art (1966) by Italian designer and artist Bruno Munari is a collection of short, illustrated essays arguing that design—grounded in problem-solving and serial production—is a genuine art form for democratic, mass-produced modern life.",
        key_facts=[
            "Author: Bruno Munari",
            "First published: 1966 (Laterza)",
            "Field: Design theory, modernism",
            "Notable framing: Designer as artist of everyday objects",
            "Tone: Aphoristic, playful, generously illustrated",
        ],
        sections=[
            ("Concept and argument", "Munari pushes back against the elevation of fine art over design, insisting that the designer’s work—the lamp, the chair, the typeface, the children’s book—reaches more people than any gallery and should be held to the same creative seriousness. Good design is invisible because it works; it is the silent art of the modern world."),
            ("Style and method", "The essays are brief, often page-length, and structured as small object-studies—oranges, peas, light bulbs, restaurant lights. The book pairs argument with photography and diagrams, performing the visual literacy it advocates."),
            ("Reception and legacy", "Design as Art is widely read in design education across Europe, where Munari is treated as a foundational figure. Its accessible style, anti-elitism, and emphasis on simplicity and play continue to influence contemporary practice in product, graphic, and interaction design."),
        ],
    ),

    # ============ 22. INFRASTRUCTURE ============
    "Code/Space": desc(
        "Code/Space: Software and Everyday Life (2011) by geographers Rob Kitchin and Martin Dodge argues that software no longer merely runs on top of physical space but increasingly produces it—constituting the airports, supermarkets, traffic systems, and homes we move through.",
        key_facts=[
            "Authors: Rob Kitchin & Martin Dodge",
            "First published: 2011 (MIT Press)",
            "Field: Software studies, human geography",
            "Key concept: “Code/space”—space whose function depends on software",
            "Method: Empirical studies of code-enabled environments",
        ],
        sections=[
            ("Concept and argument", "Kitchin and Dodge distinguish between “coded space,” which uses software but functions without it, and “code/space,” which fails when its software fails—a check-in counter without a working system stops being an airport. They argue that more and more of everyday life consists of code/space and that this carries political consequences for autonomy, accountability, and infrastructure."),
            ("Method and case studies", "The book moves through case studies of air travel, retail, domestic space, and urban management, showing how software constitutes the practical operation of contemporary environments. They draw on Lefebvre and Latour to develop a vocabulary for studying the spatiality of software."),
            ("Reception and legacy", "Code/Space is a foundational text for software studies and digital geography. It is cited widely in research on smart cities, platform urbanism, and infrastructural politics, and underwrites contemporary efforts to make algorithmic systems legible as spatial actors."),
        ],
    ),

    # ============ 23. ECOLOGICAL ============
    "Hyperobjects": desc(
        "Hyperobjects: Philosophy and Ecology after the End of the World (2013) by Timothy Morton introduces the concept of “hyperobjects”—entities so massively distributed in time and space (climate, nuclear materials, the biosphere) that human thought struggles to grasp them.",
        key_facts=[
            "Author: Timothy Morton",
            "First published: 2013 (University of Minnesota Press)",
            "Field: Ecocriticism, object-oriented ontology, philosophy",
            "Key concept: The hyperobject",
            "Lineage: Affiliated with object-oriented ontology (Graham Harman)",
        ],
        sections=[
            ("Concept and argument", "A hyperobject is viscous (it sticks to whatever it touches), nonlocal (its full presence is never anywhere in particular), phased (it appears in pieces, like the weather of climate change), interobjective (it is constituted in relations between many objects), and temporally outsized. Morton argues that hyperobjects break human aesthetic and political categories and demand new modes of thinking and attachment."),
            ("Method", "The book mixes philosophical argument, art and literary criticism, and ecological anecdote. Morton draws on Harman’s object-oriented ontology, Heidegger, Derrida, and a wide cast of artists to argue that we already live inside hyperobjects whether or not we can see them."),
            ("Reception and legacy", "Hyperobjects has been influential in contemporary art, climate humanities, and design, providing a vocabulary for working with planetary-scale phenomena. It has also been criticized for its stylistic flourish and its alignment with object-oriented ontology, but the term “hyperobject” has entered general critical use."),
        ],
    ),
    "A Cyborg Manifesto": desc(
        "A Cyborg Manifesto: Science, Technology, and Socialist-Feminism in the Late Twentieth Century (1985) by Donna Haraway proposes the cyborg—a hybrid of organism and machine—as a feminist political figure for refusing essentialist boundaries between human, animal, and machine, and between nature and culture.",
        key_facts=[
            "Author: Donna Haraway",
            "First published: 1985 (Socialist Review); collected in Simians, Cyborgs and Women (1991)",
            "Field: Feminist theory, science and technology studies",
            "Key figure: The cyborg as ironic political myth",
            "Influence: Foundational text of feminist STS and posthumanism",
        ],
        sections=[
            ("Concept and argument", "Haraway uses the cyborg to refuse the dualisms (human/animal, organism/machine, physical/non-physical) that have organized Western thought and patriarchal politics. Rather than fantasize about a return to a pure pre-technological feminism, she argues for situated, partial, blasphemous coalitions that take responsibility for the technologies they live with."),
            ("Style and method", "The essay is deliberately ironic, layered, and resistant to summary—performing the kind of unstable, hybrid identity it theorizes. It moves through feminist debates, biology, science fiction, and labour politics, building a political stance out of refusal of purity."),
            ("Reception and legacy", "The Cyborg Manifesto became a foundational text for posthumanism, feminist STS, and digital cultural theory. Its insistence on situatedness and on the political stakes of how we describe technological hybrids continues to inform work on AI, biotech, and ecology."),
        ],
    ),

    # ============ 24. BUREAUCRATIC ============
    "The Utopia of Rules": desc(
        "The Utopia of Rules: On Technology, Stupidity, and the Secret Joys of Bureaucracy (2015) by anthropologist David Graeber is a collection of essays arguing that contemporary life is saturated with paperwork and procedure, and that bureaucracy is neither neutral nor merely an inheritance of the state—it is the active form of contemporary capitalist power.",
        key_facts=[
            "Author: David Graeber",
            "First published: 2015 (Melville House)",
            "Field: Anthropology, political theory",
            "Key thesis: Neoliberalism produces more bureaucracy, not less",
            "Notable essay: “Dead Zones of the Imagination”",
        ],
        sections=[
            ("Concept and argument", "Graeber challenges the libertarian story that markets are alternatives to bureaucracy. In practice, he argues, deregulation produces more rules, not fewer: corporate compliance, audit culture, insurance forms, terms of service. Bureaucratic rationality also colonizes imagination, making certain futures (incremental procedural reform) easier to picture than others (structural change)."),
            ("Themes", "The essays range across pop culture, the history of postal services, university administration, and the strange utopian appeal of rules that promise impersonal fairness. Graeber draws on his fieldwork in Madagascar and his own experience in the contemporary academy."),
            ("Reception and legacy", "The book amplified Graeber’s reach beyond academic anthropology, contributing to broader public conversations about “bullshit jobs” (the subject of his next book) and the political economy of work. It remains a sharp resource for thinking about administrative aesthetics and the politics of paperwork."),
        ],
    ),
    "Seeing Like a State": desc(
        "Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed (1998) by political scientist James C. Scott analyses how modern states impose simplified, legible grids on complex social and ecological realities—and how those projects, from scientific forestry to compulsory villagization, repeatedly fail.",
        key_facts=[
            "Author: James C. Scott",
            "First published: 1998 (Yale University Press)",
            "Field: Political anthropology, political science",
            "Key concepts: Legibility, high modernism, mētis",
            "Famous case: Scientific forestry in Prussia and Saxony",
        ],
        sections=[
            ("Concept and argument", "Scott argues that states must make their populations and landscapes “legible” to govern—through cadastral maps, surnames, standardized weights, and grid plans. When this drive for legibility combines with a high-modernist faith in expert-led transformation, an authoritarian state, and a weakened civil society, the result is catastrophic top-down schemes: collectivization, ujamaa villages, Brasilia."),
            ("Method", "The book pairs theoretical argument with deeply researched historical case studies. Against the bird’s-eye view of state planners, Scott sets mētis: practical, local, situated knowledge accumulated through hands-on practice, which the state’s grid cannot capture."),
            ("Reception and legacy", "Seeing Like a State became a touchstone across political science, anthropology, urban planning, and STS. Its argument has been mobilized by libertarians, anarchists, and design researchers alike—and is now also drawn on in critiques of algorithmic governance and “dataveillance.”"),
        ],
    ),

    # ============ 25. FORENSIC ============
    "Forensis": desc(
        "Forensis: The Architecture of Public Truth (2014), edited by Forensic Architecture, collects essays, case studies, and visual material from the research agency’s investigations into state and corporate violence using architectural and media-forensic methods.",
        key_facts=[
            "Editor: Forensic Architecture (Eyal Weizman et al.)",
            "Publisher: Sternberg Press, 2014",
            "Field: Investigative aesthetics, architecture, human rights",
            "Method: 3D reconstruction, open-source intelligence, expert reporting",
            "Origin: Forensic Architecture agency, Goldsmiths, University of London",
        ],
        sections=[
            ("Concept and argument", "Forensis takes the Latin root of “forensic”—the forum—as the figure for an investigative practice that brings buildings, sensors, and images as expert witnesses into legal and political arenas. Its claim is that architecture is not merely backdrop to violence but evidence: material objects can be read, cross-referenced with sensor data and testimony, and made to speak."),
            ("Method", "The volume documents investigations such as the targeting of Palestinian neighbourhoods, drone strikes in Pakistan, and migrant boat tragedies in the Mediterranean. Each case develops techniques for reconstructing events from imagery, witness testimony, satellite data, and architectural traces."),
            ("Reception and legacy", "Forensis became a key reference for contemporary investigative aesthetics, influencing journalism, human-rights advocacy, and artistic practice. Forensic Architecture’s exhibitions and reports have been used in legal proceedings, parliamentary inquiries, and international tribunals."),
        ],
    ),

    # ============ 26. SPECTRAL ============
    "Ghosts of My Life": desc(
        "Ghosts of My Life: Writings on Depression, Hauntology and Lost Futures (2014) by Mark Fisher collects essays on music, film, and culture that diagnose the present as haunted by futures that were promised but never arrived.",
        key_facts=[
            "Author: Mark Fisher",
            "First published: 2014 (Zero Books)",
            "Field: Cultural criticism, music writing, hauntology",
            "Key concept: “Lost futures”",
            "Companion to: Capitalist Realism (2009)",
        ],
        sections=[
            ("Concept and argument", "Following Derrida’s Specters of Marx, Fisher uses “hauntology” to describe a culture that no longer produces genuinely new forms but instead recycles past styles—as if the future has been cancelled. He links this aesthetic stagnation to the political stalemate of capitalist realism and to a personal experience of depression that he reads as historically situated rather than merely individual."),
            ("Themes", "The book moves between dub, post-punk, Burial, John Le Carré, Christopher Nolan, and reality television, treating each as evidence of the slow cancellation of the future. Fisher’s writing is essayistic, mournful, and intermittently angry."),
            ("Reception and legacy", "Ghosts of My Life consolidated Fisher’s influence on a generation of cultural critics, musicians, and political theorists. Its vocabulary of hauntology and lost futures has become a standard tool for analysing nostalgia, vaporwave, retromania, and platform-era cultural production."),
        ],
    ),
    "Specters of Marx": desc(
        "Specters of Marx: The State of the Debt, the Work of Mourning and the New International (1993) by Jacques Derrida is a philosophical meditation on Marx’s legacy after the end of state socialism, introducing the term “hauntology” to describe how the past inhabits and conditions the present.",
        key_facts=[
            "Author: Jacques Derrida",
            "First published: 1993 (French); 1994 (English, Routledge)",
            "Field: Continental philosophy, political theory, deconstruction",
            "Key concept: Hauntology",
            "Context: Post-1989, the “end of history” debates",
        ],
        sections=[
            ("Concept and argument", "Against triumphalist claims that the collapse of state socialism had ended Marxism, Derrida argues that Marx’s ghosts cannot be exorcised: the inheritance of his critique haunts a global order producing extreme inequality and unmet promises. “Hauntology,” a pun on ontology in French, names a mode of being that is neither presence nor absence but a returning."),
            ("Method", "Drawing on Hamlet, Marx’s own writing, and Francis Fukuyama’s The End of History, Derrida develops a politics of mourning and inheritance: to inherit Marx responsibly is to keep his critique open rather than to canonize or reject it. He also outlines a “new international,” a non-state, non-party form of solidarity against the dogmas of the new world order."),
            ("Reception and legacy", "Specters of Marx provoked sharp debates among Marxists and deconstructionists alike. Its vocabulary of hauntology was later adopted in cultural studies—especially by Mark Fisher—to describe artistic and political conditions of stalled futurity in the 21st century."),
        ],
    ),

    # ============ 27. CARTOGRAPHIC ============
    "The Power of Maps": desc(
        "The Power of Maps (1992) by cartographer and theorist Denis Wood argues that maps are not transparent windows on the world but rhetorical objects: every map serves interests, makes claims, and silences alternatives.",
        key_facts=[
            "Author: Denis Wood (with John Fels)",
            "First published: 1992 (Guilford Press)",
            "Field: Critical cartography",
            "Sequel: Rethinking the Power of Maps (2010)",
            "Key argument: Maps are arguments, not neutral records",
        ],
        sections=[
            ("Concept and argument", "Wood dismantles the idea that the value of a map is its accuracy alone. Maps choose what to include and what to omit; they encode property, sovereignty, and ideology in apparently technical conventions. Reading a map well means reading its interests."),
            ("Method", "The book moves between real-world examples—national atlases, road maps, geological surveys, propaganda maps—and semiotic analysis of how cartographic codes naturalize political claims. It is illustrated throughout, treating each figure as primary evidence."),
            ("Reception and legacy", "The Power of Maps became a foundational text of critical cartography, influencing geographers, designers, and artists working with mapping. The argument has since been extended to digital cartography, geospatial data, and platform mapping (Google Maps, OpenStreetMap), where the same questions of authorship and interest re-emerge in new form."),
        ],
    ),

    # ============ 28. MEDICAL ============
    "Illness as Metaphor": desc(
        "Illness as Metaphor (1978) by Susan Sontag is a critical essay arguing that the metaphors we attach to diseases—especially tuberculosis and cancer—distort the experience of illness and stigmatize the ill.",
        key_facts=[
            "Author: Susan Sontag",
            "First published: 1978 (Farrar, Straus and Giroux)",
            "Field: Cultural criticism, medical humanities",
            "Sequel: AIDS and Its Metaphors (1989)",
            "Origin: Written while Sontag was being treated for cancer",
        ],
        sections=[
            ("Concept and argument", "Sontag argues that diseases of uncertain cause attract elaborate metaphorical apparatus—TB as romantic spiritual refinement, cancer as repression and rage—which moralizes illness and shifts responsibility onto sufferers. She calls for a demetaphorized language of illness that lets diseases be treated as biological events rather than character verdicts."),
            ("Method", "Drawing on literary and historical sources from Romantic poetry to mid-century psychotherapy, Sontag traces how disease metaphors evolve and migrate. The 1989 follow-up extends the analysis to HIV/AIDS and the language of contamination."),
            ("Reception and legacy", "Illness as Metaphor became foundational in medical humanities and disability studies. Its argument informs ongoing debates about how language shapes public health communication, from the framing of obesity to the rhetoric of pandemics."),
        ],
    ),

    # ============ 29. ARCHITECTURAL ============
    "The Poetics of Space": desc(
        "The Poetics of Space (La poétique de l’espace, 1958) by French philosopher Gaston Bachelard is a phenomenological meditation on the imaginative and emotional life of domestic spaces—houses, attics, drawers, shells—and how they shape the inner life.",
        key_facts=[
            "Author: Gaston Bachelard",
            "First published: 1958 (Presses Universitaires de France)",
            "Field: Phenomenology, philosophy of imagination",
            "Key concept: “Topoanalysis”—study of intimate space",
            "Methodology: Reading poetry as evidence of phenomenological experience",
        ],
        sections=[
            ("Concept and argument", "Bachelard treats the house as a primary instrument for analysing the soul. Each part—cellar, attic, corner, nest, shell—is a chamber of memory and imagination. He proposes “topoanalysis” as a counterpart to psychoanalysis: study not of repressed events but of the spaces in which the self resonates."),
            ("Method", "Rather than survey buildings, Bachelard reads poets (Baudelaire, Rilke, Supervielle) to access the felt life of dwellings. The book is itself written in a lyrical, almost reverential register that performs the imaginative attention it advocates."),
            ("Reception and legacy", "The Poetics of Space has had outsized influence on architecture, literary criticism, and design theory. Its claim that buildings are felt before they are analyzed informs contemporary practice in architectural phenomenology, atmosphere studies, and interior design."),
        ],
    ),

    # ============ 30. MILITARY ============
    "On War": desc(
        "On War (Vom Kriege, published posthumously 1832–37) by Prussian general Carl von Clausewitz is the foundational modern treatise on the philosophy of war, defining war as the continuation of politics by other means.",
        key_facts=[
            "Author: Carl von Clausewitz",
            "First published: 1832–1837 (posthumously)",
            "Field: Military theory, political philosophy",
            "Key concepts: “Fog of war,” “friction,” the trinity of people–army–government",
            "Famous dictum: War is the continuation of politics by other means",
        ],
        sections=[
            ("Concept and argument", "Clausewitz analyses war as an instrument of policy, never an end in itself. He develops the concept of friction—the gap between plans and execution—and emphasizes the role of chance, morale, and political will alongside force. His trinity—people, army, government—reframes war as a fundamentally social phenomenon."),
            ("Method", "The book is unfinished, edited by Clausewitz’s widow Marie. Its arguments are recursive and dialectical, mixing detailed analyses of Napoleonic campaigns with philosophical reflections on absolute and limited war. The text rewards re-reading but resists summary."),
            ("Reception and legacy", "On War became the canonical text of modern strategic thought. It has been read by generals, statesmen, and revolutionaries alike—Lenin, Eisenhower, and Mao among them—and remains required reading at war colleges and in international-relations programs. Its insights into information warfare, friction, and political constraint have proved adaptable to contemporary irregular and information conflict."),
        ],
    ),
    "The Art of War": desc(
        "The Art of War (Sun Tzu Bingfa) is an ancient Chinese military treatise traditionally attributed to general Sun Tzu, dated to the late Spring and Autumn period (c. 5th century BCE). It is one of the most influential works on strategy in any tradition.",
        key_facts=[
            "Attributed author: Sun Tzu (Sun Wu)",
            "Composed: c. 5th century BCE",
            "Field: Military strategy, philosophy",
            "Structure: 13 chapters on strategy, terrain, leadership, deception",
            "Influence: Used widely in military, business, and political strategy",
        ],
        sections=[
            ("Concept and argument", "The Art of War treats war as a domain in which victory belongs to the side that has best understood itself, its enemy, and the conditions of conflict before the first engagement. Force is a last resort; deception, positioning, intelligence, and morale are primary. Famous lines—“all warfare is based on deception,” “the greatest victory is that which requires no battle”—distil the core ethos."),
            ("Method", "The text is organized into thirteen short chapters, each devoted to a topic: laying plans, waging war, attack by stratagem, tactical dispositions, energy, weak and strong points, the use of spies. Its aphoristic style invites continual reinterpretation and has produced a vast commentarial tradition."),
            ("Reception and legacy", "The Art of War has been used by Chinese strategists, Japanese samurai, modern military planners, and—in the late 20th and 21st centuries—by business strategists, sports coaches, and political consultants. It is one of the few texts equally cited in military academies and in management literature, a measure of its abstraction and adaptability."),
        ],
    ),

}


def src(label, url, type_="wikipedia"):
    return {"label": label, "url": url, "type": type_}


# Sources are keyed by exact text title. Each list typically contains
# (a) the Wikipedia article for the book/essay (if one exists), and
# (b) the Wikipedia article for the author.
SOURCES = {
    # Geopolitical
    "Imagined Communities": [
        src("Wikipedia — Imagined Communities", "https://en.wikipedia.org/wiki/Imagined_Communities"),
        src("Wikipedia — Benedict Anderson", "https://en.wikipedia.org/wiki/Benedict_Anderson", "wikipedia_author"),
    ],
    "The Revenge of Geography": [
        src("Wikipedia — The Revenge of Geography", "https://en.wikipedia.org/wiki/The_Revenge_of_Geography"),
        src("Wikipedia — Robert D. Kaplan", "https://en.wikipedia.org/wiki/Robert_D._Kaplan", "wikipedia_author"),
    ],
    "Prisoners of Geography": [
        src("Wikipedia — Prisoners of Geography", "https://en.wikipedia.org/wiki/Prisoners_of_Geography"),
        src("Wikipedia — Tim Marshall", "https://en.wikipedia.org/wiki/Tim_Marshall_(journalist)", "wikipedia_author"),
    ],
    # Technofeudal
    "Technofeudalism: What Killed Capitalism": [
        src("Wikipedia — Technofeudalism", "https://en.wikipedia.org/wiki/Technofeudalism"),
        src("Wikipedia — Yanis Varoufakis", "https://en.wikipedia.org/wiki/Yanis_Varoufakis", "wikipedia_author"),
    ],
    "Platform Capitalism": [
        src("Wikipedia — Nick Srnicek", "https://en.wikipedia.org/wiki/Nick_Srnicek", "wikipedia_author"),
        src("Polity Books — Platform Capitalism", "https://politybooks.com/bookdetail/?isbn=9781509504879", "publisher"),
    ],
    "The Stack": [
        src("Wikipedia — Benjamin H. Bratton", "https://en.wikipedia.org/wiki/Benjamin_H._Bratton", "wikipedia_author"),
        src("MIT Press — The Stack", "https://mitpress.mit.edu/9780262029575/the-stack/", "publisher"),
    ],
    # Political Economy
    "Capital": [
        src("Wikipedia — Das Kapital", "https://en.wikipedia.org/wiki/Das_Kapital"),
        src("Wikipedia — Karl Marx", "https://en.wikipedia.org/wiki/Karl_Marx", "wikipedia_author"),
    ],
    "The Wealth of Networks": [
        src("Wikipedia — The Wealth of Networks", "https://en.wikipedia.org/wiki/The_Wealth_of_Networks"),
        src("Wikipedia — Yochai Benkler", "https://en.wikipedia.org/wiki/Yochai_Benkler", "wikipedia_author"),
    ],
    "Capitalist Realism": [
        src("Wikipedia — Capitalist Realism (Fisher)", "https://en.wikipedia.org/wiki/Capitalist_Realism"),
        src("Wikipedia — Mark Fisher", "https://en.wikipedia.org/wiki/Mark_Fisher_(theorist)", "wikipedia_author"),
    ],
    # Postcolonial
    "Orientalism": [
        src("Wikipedia — Orientalism (book)", "https://en.wikipedia.org/wiki/Orientalism_(book)"),
        src("Wikipedia — Edward Said", "https://en.wikipedia.org/wiki/Edward_Said", "wikipedia_author"),
    ],
    "Can the Subaltern Speak?": [
        src("Wikipedia — Can the Subaltern Speak?", "https://en.wikipedia.org/wiki/Can_the_Subaltern_Speak%3F"),
        src("Wikipedia — Gayatri Chakravorty Spivak", "https://en.wikipedia.org/wiki/Gayatri_Chakravorty_Spivak", "wikipedia_author"),
    ],
    "The Location of Culture": [
        src("Wikipedia — Homi K. Bhabha", "https://en.wikipedia.org/wiki/Homi_K._Bhabha", "wikipedia_author"),
        src("Routledge — The Location of Culture", "https://www.routledge.com/The-Location-of-Culture/Bhabha/p/book/9780415336390", "publisher"),
    ],
    # Diaspora
    "Diaspora": [
        src("Wikipedia — James Clifford", "https://en.wikipedia.org/wiki/James_Clifford_(historian)", "wikipedia_author"),
        src("Cultural Anthropology — Diasporas (Clifford, 1994)", "https://journals.americananthro.org/index.php/cuan/article/view/586", "journal"),
    ],
    "Cartographies of Diaspora": [
        src("Wikipedia — Avtar Brah", "https://en.wikipedia.org/wiki/Avtar_Brah", "wikipedia_author"),
        src("Routledge — Cartographies of Diaspora", "https://www.routledge.com/Cartographies-of-Diaspora-Contesting-Identities/Brah/p/book/9780415121262", "publisher"),
    ],
    # Feminist
    "Gender Trouble": [
        src("Wikipedia — Gender Trouble", "https://en.wikipedia.org/wiki/Gender_Trouble"),
        src("Wikipedia — Judith Butler", "https://en.wikipedia.org/wiki/Judith_Butler", "wikipedia_author"),
    ],
    "The Second Sex": [
        src("Wikipedia — The Second Sex", "https://en.wikipedia.org/wiki/The_Second_Sex"),
        src("Wikipedia — Simone de Beauvoir", "https://en.wikipedia.org/wiki/Simone_de_Beauvoir", "wikipedia_author"),
    ],
    "Caliban and the Witch": [
        src("Wikipedia — Caliban and the Witch", "https://en.wikipedia.org/wiki/Caliban_and_the_Witch"),
        src("Wikipedia — Silvia Federici", "https://en.wikipedia.org/wiki/Silvia_Federici", "wikipedia_author"),
    ],
    # Queer
    "Cruising Utopia": [
        src("Wikipedia — José Esteban Muñoz", "https://en.wikipedia.org/wiki/Jos%C3%A9_Esteban_Mu%C3%B1oz", "wikipedia_author"),
        src("NYU Press — Cruising Utopia", "https://nyupress.org/9781479874569/cruising-utopia-10th-anniversary-edition/", "publisher"),
    ],
    "Epistemology of the Closet": [
        src("Wikipedia — Epistemology of the Closet", "https://en.wikipedia.org/wiki/Epistemology_of_the_Closet"),
        src("Wikipedia — Eve Kosofsky Sedgwick", "https://en.wikipedia.org/wiki/Eve_Kosofsky_Sedgwick", "wikipedia_author"),
    ],
    # Historical
    "The Archaeology of Knowledge": [
        src("Wikipedia — The Archaeology of Knowledge", "https://en.wikipedia.org/wiki/The_Archaeology_of_Knowledge"),
        src("Wikipedia — Michel Foucault", "https://en.wikipedia.org/wiki/Michel_Foucault", "wikipedia_author"),
    ],
    "On the Uses and Disadvantages of History for Life": [
        src("Wikipedia — On the Use and Abuse of History for Life", "https://en.wikipedia.org/wiki/On_the_Use_and_Abuse_of_History_for_Life"),
        src("Wikipedia — Friedrich Nietzsche", "https://en.wikipedia.org/wiki/Friedrich_Nietzsche", "wikipedia_author"),
    ],
    # Folkloristics
    "The Study of Folklore": [
        src("Wikipedia — Alan Dundes", "https://en.wikipedia.org/wiki/Alan_Dundes", "wikipedia_author"),
        src("Internet Archive — The Study of Folklore", "https://archive.org/details/studyoffolklore0000dund", "archive"),
    ],
    "Memes in Digital Culture": [
        src("Wikipedia — Limor Shifman", "https://en.wikipedia.org/wiki/Limor_Shifman", "wikipedia_author"),
        src("MIT Press — Memes in Digital Culture", "https://mitpress.mit.edu/9780262525435/memes-in-digital-culture/", "publisher"),
    ],
    # Religious
    "The Sacred and the Profane": [
        src("Wikipedia — The Sacred and the Profane", "https://en.wikipedia.org/wiki/The_Sacred_and_the_Profane"),
        src("Wikipedia — Mircea Eliade", "https://en.wikipedia.org/wiki/Mircea_Eliade", "wikipedia_author"),
    ],
    "Ritual Theory, Ritual Practice": [
        src("Wikipedia — Catherine Bell (religious studies scholar)", "https://en.wikipedia.org/wiki/Catherine_Bell_(religious_studies_scholar)", "wikipedia_author"),
        src("Oxford UP — Ritual Theory, Ritual Practice", "https://global.oup.com/academic/product/ritual-theory-ritual-practice-9780199735105", "publisher"),
    ],
    # Semiotic
    "Mythologies": [
        src("Wikipedia — Mythologies (book)", "https://en.wikipedia.org/wiki/Mythologies_(book)"),
        src("Wikipedia — Roland Barthes", "https://en.wikipedia.org/wiki/Roland_Barthes", "wikipedia_author"),
    ],
    "Course in General Linguistics": [
        src("Wikipedia — Course in General Linguistics", "https://en.wikipedia.org/wiki/Course_in_General_Linguistics"),
        src("Wikipedia — Ferdinand de Saussure", "https://en.wikipedia.org/wiki/Ferdinand_de_Saussure", "wikipedia_author"),
    ],
    # Visual Language
    "Ways of Seeing": [
        src("Wikipedia — Ways of Seeing", "https://en.wikipedia.org/wiki/Ways_of_Seeing"),
        src("Wikipedia — John Berger", "https://en.wikipedia.org/wiki/John_Berger", "wikipedia_author"),
    ],
    "Understanding Comics": [
        src("Wikipedia — Understanding Comics", "https://en.wikipedia.org/wiki/Understanding_Comics"),
        src("Wikipedia — Scott McCloud", "https://en.wikipedia.org/wiki/Scott_McCloud", "wikipedia_author"),
    ],
    # Interface
    "The Interface Effect": [
        src("Wikipedia — Alexander R. Galloway", "https://en.wikipedia.org/wiki/Alexander_R._Galloway", "wikipedia_author"),
        src("Polity — The Interface Effect", "https://politybooks.com/bookdetail/?isbn=9780745662527", "publisher"),
    ],
    "Interface Culture": [
        src("Wikipedia — Steven Berlin Johnson", "https://en.wikipedia.org/wiki/Steven_Berlin_Johnson", "wikipedia_author"),
        src("HarperCollins — Interface Culture", "https://www.harpercollins.com/products/interface-culture-steven-johnson", "publisher"),
    ],
    # Algorithmic
    "Algorithms of Oppression": [
        src("Wikipedia — Algorithms of Oppression", "https://en.wikipedia.org/wiki/Algorithms_of_Oppression"),
        src("Wikipedia — Safiya Noble", "https://en.wikipedia.org/wiki/Safiya_Noble", "wikipedia_author"),
    ],
    "Weapons of Math Destruction": [
        src("Wikipedia — Weapons of Math Destruction", "https://en.wikipedia.org/wiki/Weapons_of_Math_Destruction"),
        src("Wikipedia — Cathy O'Neil", "https://en.wikipedia.org/wiki/Cathy_O%27Neil", "wikipedia_author"),
    ],
    # Affective
    "The Cultural Politics of Emotion": [
        src("Wikipedia — Sara Ahmed", "https://en.wikipedia.org/wiki/Sara_Ahmed_(scholar)", "wikipedia_author"),
        src("Edinburgh UP — The Cultural Politics of Emotion", "https://edinburghuniversitypress.com/book-the-cultural-politics-of-emotion.html", "publisher"),
    ],
    "Cruel Optimism": [
        src("Wikipedia — Lauren Berlant", "https://en.wikipedia.org/wiki/Lauren_Berlant", "wikipedia_author"),
        src("Duke UP — Cruel Optimism", "https://www.dukeupress.edu/cruel-optimism", "publisher"),
    ],
    # Trauma
    "Trauma and Recovery": [
        src("Wikipedia — Trauma and Recovery", "https://en.wikipedia.org/wiki/Trauma_and_Recovery"),
        src("Wikipedia — Judith Lewis Herman", "https://en.wikipedia.org/wiki/Judith_Lewis_Herman", "wikipedia_author"),
    ],
    "Regarding the Pain of Others": [
        src("Wikipedia — Regarding the Pain of Others", "https://en.wikipedia.org/wiki/Regarding_the_Pain_of_Others"),
        src("Wikipedia — Susan Sontag", "https://en.wikipedia.org/wiki/Susan_Sontag", "wikipedia_author"),
    ],
    # Propaganda
    "Propaganda": [
        src("Wikipedia — Propaganda (book)", "https://en.wikipedia.org/wiki/Propaganda_(book)"),
        src("Wikipedia — Edward Bernays", "https://en.wikipedia.org/wiki/Edward_Bernays", "wikipedia_author"),
    ],
    "Manufacturing Consent": [
        src("Wikipedia — Manufacturing Consent", "https://en.wikipedia.org/wiki/Manufacturing_Consent"),
        src("Wikipedia — Noam Chomsky", "https://en.wikipedia.org/wiki/Noam_Chomsky", "wikipedia_author"),
    ],
    # Memetic Evolution
    "The Selfish Gene": [
        src("Wikipedia — The Selfish Gene", "https://en.wikipedia.org/wiki/The_Selfish_Gene"),
        src("Wikipedia — Richard Dawkins", "https://en.wikipedia.org/wiki/Richard_Dawkins", "wikipedia_author"),
    ],
    # Anthropological
    "The Interpretation of Cultures": [
        src("Wikipedia — The Interpretation of Cultures", "https://en.wikipedia.org/wiki/The_Interpretation_of_Cultures"),
        src("Wikipedia — Clifford Geertz", "https://en.wikipedia.org/wiki/Clifford_Geertz", "wikipedia_author"),
    ],
    "Purity and Danger": [
        src("Wikipedia — Purity and Danger", "https://en.wikipedia.org/wiki/Purity_and_Danger"),
        src("Wikipedia — Mary Douglas", "https://en.wikipedia.org/wiki/Mary_Douglas", "wikipedia_author"),
    ],
    # Sociological
    "The Presentation of Self in Everyday Life": [
        src("Wikipedia — The Presentation of Self in Everyday Life", "https://en.wikipedia.org/wiki/The_Presentation_of_Self_in_Everyday_Life"),
        src("Wikipedia — Erving Goffman", "https://en.wikipedia.org/wiki/Erving_Goffman", "wikipedia_author"),
    ],
    "Distinction": [
        src("Wikipedia — Distinction (book)", "https://en.wikipedia.org/wiki/Distinction_(book)"),
        src("Wikipedia — Pierre Bourdieu", "https://en.wikipedia.org/wiki/Pierre_Bourdieu", "wikipedia_author"),
    ],
    # Designerly
    "The Design of Everyday Things": [
        src("Wikipedia — The Design of Everyday Things", "https://en.wikipedia.org/wiki/The_Design_of_Everyday_Things"),
        src("Wikipedia — Don Norman", "https://en.wikipedia.org/wiki/Don_Norman", "wikipedia_author"),
    ],
    "Design as Art": [
        src("Wikipedia — Bruno Munari", "https://en.wikipedia.org/wiki/Bruno_Munari", "wikipedia_author"),
        src("Penguin — Design as Art", "https://www.penguin.co.uk/books/19854/design-as-art-by-bruno-munari/9780141035819", "publisher"),
    ],
    # Infrastructure
    "Code/Space": [
        src("MIT Press — Code/Space", "https://mitpress.mit.edu/9780262525497/codespace/", "publisher"),
        src("Wikipedia — Rob Kitchin", "https://en.wikipedia.org/wiki/Rob_Kitchin", "wikipedia_author"),
    ],
    # Ecological
    "Hyperobjects": [
        src("Wikipedia — Hyperobjects", "https://en.wikipedia.org/wiki/Hyperobjects"),
        src("Wikipedia — Timothy Morton", "https://en.wikipedia.org/wiki/Timothy_Morton", "wikipedia_author"),
    ],
    "A Cyborg Manifesto": [
        src("Wikipedia — A Cyborg Manifesto", "https://en.wikipedia.org/wiki/A_Cyborg_Manifesto"),
        src("Wikipedia — Donna Haraway", "https://en.wikipedia.org/wiki/Donna_Haraway", "wikipedia_author"),
    ],
    # Bureaucratic
    "The Utopia of Rules": [
        src("Wikipedia — The Utopia of Rules", "https://en.wikipedia.org/wiki/The_Utopia_of_Rules"),
        src("Wikipedia — David Graeber", "https://en.wikipedia.org/wiki/David_Graeber", "wikipedia_author"),
    ],
    "Seeing Like a State": [
        src("Wikipedia — Seeing Like a State", "https://en.wikipedia.org/wiki/Seeing_Like_a_State"),
        src("Wikipedia — James C. Scott", "https://en.wikipedia.org/wiki/James_C._Scott", "wikipedia_author"),
    ],
    # Forensic
    "Forensis": [
        src("Wikipedia — Forensic Architecture", "https://en.wikipedia.org/wiki/Forensic_Architecture", "wikipedia_author"),
        src("Sternberg Press — Forensis", "https://www.sternberg-press.com/product/forensis/", "publisher"),
    ],
    # Spectral
    "Ghosts of My Life": [
        src("Wikipedia — Mark Fisher", "https://en.wikipedia.org/wiki/Mark_Fisher_(theorist)", "wikipedia_author"),
        src("Zero Books — Ghosts of My Life", "https://www.zero-books.net/books/ghosts-of-my-life", "publisher"),
    ],
    "Specters of Marx": [
        src("Wikipedia — Specters of Marx", "https://en.wikipedia.org/wiki/Specters_of_Marx"),
        src("Wikipedia — Jacques Derrida", "https://en.wikipedia.org/wiki/Jacques_Derrida", "wikipedia_author"),
    ],
    # Cartographic
    "The Power of Maps": [
        src("Wikipedia — Denis Wood", "https://en.wikipedia.org/wiki/Denis_Wood", "wikipedia_author"),
        src("Guilford Press — Rethinking the Power of Maps", "https://www.guilford.com/books/Rethinking-the-Power-of-Maps/Denis-Wood/9781593853662", "publisher"),
    ],
    # Medical
    "Illness as Metaphor": [
        src("Wikipedia — Illness as Metaphor", "https://en.wikipedia.org/wiki/Illness_as_Metaphor"),
        src("Wikipedia — Susan Sontag", "https://en.wikipedia.org/wiki/Susan_Sontag", "wikipedia_author"),
    ],
    # Architectural
    "The Poetics of Space": [
        src("Wikipedia — The Poetics of Space", "https://en.wikipedia.org/wiki/The_Poetics_of_Space"),
        src("Wikipedia — Gaston Bachelard", "https://en.wikipedia.org/wiki/Gaston_Bachelard", "wikipedia_author"),
    ],
    # Military
    "On War": [
        src("Wikipedia — On War", "https://en.wikipedia.org/wiki/On_War"),
        src("Wikipedia — Carl von Clausewitz", "https://en.wikipedia.org/wiki/Carl_von_Clausewitz", "wikipedia_author"),
    ],
    "The Art of War": [
        src("Wikipedia — The Art of War", "https://en.wikipedia.org/wiki/The_Art_of_War"),
        src("Wikipedia — Sun Tzu", "https://en.wikipedia.org/wiki/Sun_Tzu", "wikipedia_author"),
    ],
}


# -------- Apply --------
def main():
    with open(LENSES_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    matched_desc = 0
    matched_src = 0
    missing_desc = []
    missing_src = []
    for lens in data["lenses"]:
        for t in lens["foundational_texts"]:
            d = DESCRIPTIONS.get(t["title"])
            if d is not None:
                t["description"] = d
                matched_desc += 1
            else:
                missing_desc.append((lens["id"], t["title"]))
            s = SOURCES.get(t["title"])
            if s is not None:
                t["sources"] = s
                matched_src += 1
            else:
                missing_src.append((lens["id"], t["title"]))

    with open(LENSES_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # Re-embed in index.html
    with open(INDEX_HTML, "r", encoding="utf-8") as f:
        html = f.read()
    new_json = json.dumps(data, ensure_ascii=False, indent=2)
    html = re.sub(
        r'(<script type="application/json" id="lenses-data">)[\s\S]*?(</script>)',
        lambda m: m.group(1) + "\n" + new_json + "\n" + m.group(2),
        html,
        count=1,
    )
    with open(INDEX_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    total = sum(len(l["foundational_texts"]) for l in data["lenses"])
    print(f"Total texts: {total}")
    print(f"Texts with description: {matched_desc} (missing: {len(missing_desc)})")
    print(f"Texts with sources:     {matched_src} (missing: {len(missing_src)})")
    if missing_desc:
        print("Missing descriptions:")
        for u in missing_desc:
            print("  ", u)
    if missing_src:
        print("Missing sources:")
        for u in missing_src:
            print("  ", u)


if __name__ == "__main__":
    main()
