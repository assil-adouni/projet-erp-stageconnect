# Diagrammes — StageConnect

Les diagrammes ci-dessous sont en Mermaid : GitHub les affiche directement. Pour les insérer dans le rapport, collez le code sur https://mermaid.live et exportez en PNG.

## 1. Diagramme de cas d'utilisation

```mermaid
flowchart LR
    V([Visiteur / Candidat])
    E([Entreprise partenaire])
    R([Recruteur / Administrateur])
    A([Agent IA n8n])

    subgraph SYS[Plateforme StageConnect]
        U1(Consulter les offres)
        U2(Postuler avec un CV)
        U3(Discuter avec le chatbot)
        U4(Suivre sa candidature)
        U5(Publier une offre)
        U6(Consulter les candidats et leur score)
        U7(Gérer les offres et le pipeline)
        U8(Gérer les conventions de stage)
        U9(Consulter le matching IA)
        U10(Analyser un CV et calculer le score)
        U11(Répondre aux questions et recommander)
        U12(Créer une piste CRM)
    end

    V --- U1
    V --- U2
    V --- U3
    V --- U4
    E --- U5
    E --- U6
    E --- U8
    R --- U7
    R --- U8
    R --- U9
    A --- U10
    A --- U11
    A --- U12
    U2 -. include .-> U10
    U3 -. include .-> U11
    U3 -. extend .-> U12
```

## 2. Processus BPMN : candidature, analyse IA et décision

```mermaid
flowchart TB
    subgraph C[Candidat]
        c1([Début]) --> c2[Consulter les offres]
        c2 --> c3[Postuler et déposer son CV]
        c9[Recevoir la réponse]
        c9 --> c10([Fin])
    end

    subgraph O[Odoo]
        o1[Créer la candidature]
        o2[Envoyer le webhook à n8n]
        o3[Afficher score, compétences et résumé]
        o4{Décision du recruteur}
        o5[Créer la convention de stage]
        o6[Suivre : envoyée, signée, en cours, terminée]
    end

    subgraph N[Workflow n8n et Agent IA]
        n1[Lire candidature et offre dans Odoo]
        n2[Extraire le texte du CV PDF]
        n3[Agent IA : extraire les compétences et noter le CV]
        n4{Score}
        n5[Mettre à jour la fiche dans Odoo]
    end

    c3 --> o1 --> o2 --> n1 --> n2 --> n3 --> n4
    n4 -->|70 et plus : présélectionné| n5
    n4 -->|40 à 69 : à examiner| n5
    n4 -->|moins de 40 : refus| n5
    n4 -->|CV illisible : vérification manuelle| n5
    n5 --> o3 --> o4
    o4 -->|Accepter| o5 --> o6 --> c9
    o4 -->|Refuser| c9
```

## 3. Processus BPMN : chatbot IA

```mermaid
flowchart TB
    subgraph V[Visiteur]
        v1([Ouvre le site Odoo]) --> v2[Écrit au chatbot]
        v6[Reçoit la réponse] --> v7([Fin])
    end
    subgraph N[n8n : Chat Trigger et Agent IA]
        n1[Recevoir le message]
        n2{Intention ?}
        n3[Outil search_jobs]
        n4[Outil check_application_status]
        n5[Outil create_crm_lead]
        n6[Rédiger la réponse]
    end
    subgraph O[Odoo]
        o1[(Offres hr.job)]
        o2[(Candidatures hr.applicant)]
        o3[(Pistes CRM)]
    end
    v2 --> n1 --> n2
    n2 -->|Chercher ou recommander| n3 --> o1 --> n6
    n2 -->|Suivi de candidature| n4 --> o2 --> n6
    n2 -->|Parler à un recruteur| n5 --> o3 --> n6
    n6 --> v6
```
