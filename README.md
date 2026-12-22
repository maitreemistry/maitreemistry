<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Maitree Mistry. I turn coco and tea into code, and thoughts into poetry. Beside it, a glass of chai whose steam is made of code keywords and the tools I build with: SELECT, redis, commit, fsync, go func, Spring, docker, socket, @Bean, SYN and git push." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/maitree-mistry-1927392b8"><img src="assets/btn-linkedin.svg" height="44" alt="LinkedIn" /></a>
  <a href="https://x.com/maitree_mistry"><img src="assets/btn-x.svg" height="44" alt="X / Twitter" /></a>
  <a href="https://github.com/maitreemistry?tab=repositories"><img src="assets/btn-repos.svg" height="44" alt="All repositories" /></a>
</p>

## Ask my database about me

I wrote a relational database, so I put myself in it. This is its real output.

<p align="center">
  <img src="assets/terminal.svg" width="100%" alt="A mini-db session. SELECT field, value FROM me returns: name Maitree Mistry; from Valsad, Gujarat, India; studying B.Tech Computer Engineering, PDEU, 2023-2027; minor Internet of Things; focus backend, system design, Java, Spring Boot, Python; fuel coco and tea; also poet. Searching for the field 'bored' returns 0 rows." />
</p>

<details>
<summary><b>Run these queries yourself</b></summary>
<br>

You need Go 1.27 or newer. In a Linux or macOS terminal, or WSL:

```bash
git clone https://github.com/maitreemistry/maitreemistry.git
git clone https://github.com/maitreemistry/mini-db.git
cd mini-db
go build -o minidb ./cmd/minidb
./minidb maitree.db < ../maitreemistry/maitree.sql   # load me
./minidb maitree.db                                  # talk to me
```

Then try:

```sql
SELECT company, role FROM work WHERE year >= 2025
EXPLAIN SELECT * FROM projects WHERE id = 1
SELECT value FROM me WHERE field = 'fuel'
```

</details>

## Things I've built

<a href="https://github.com/maitreemistry/mini-db"><img src="assets/minidb.svg" width="100%" alt="mini-db, a relational database from scratch in Go. 1.9 microseconds to find a row by primary key, 298,000 rows inserted per second, 3,100 times faster email lookup with an index. An animation shows a lookup travelling down a B+ tree." /></a>

A small database in the style of SQLite, using only the Go standard library. It has its own SQL parser, B+ trees on 4 KB pages, a query planner, and a write-ahead log that survives crashes.

`Go` `B+ trees` `SQL parser` `Write-ahead log` `Query planner`

<details>
<summary><b>Follow a query from text to disk</b></summary>
<br>

```mermaid
flowchart LR
  A[SQL text] --> B[Tokenizer and parser]
  B --> C[Planner]
  C --> D[Executor]
  D --> E[B+ tree]
  E --> F[Pager, 4 KB pages]
  F --> G[(Data file)]
  F --> H[(Write-ahead log)]
```

The planner picks a point lookup, an index lookup, a range scan or a full scan. `EXPLAIN` shows which one.

</details>

<details>
<summary><b>What happens if the power goes out?</b></summary>
<br>

| The power fails | What you find when you reopen it |
|---|---|
| before `COMMIT` | the last committed state |
| while the log is being written | the torn transaction is spotted and discarded |
| after the log reaches disk | the transaction is replayed |
| while pages are copied to the data file | the log is still complete, so it is replayed |

The tests cut the log at every byte, and flip every byte, to check this.

</details>

<details>
<summary><b>How does it compare with SQLite?</b></summary>
<br>

| Workload | mini-db | SQLite |
|---|---:|---:|
| 100,000 inserts, one transaction | 299.5 ms | 211.5 ms |
| 1,000 inserts, each committed alone | 1,032.6 ms | 673.6 ms |
| 10 full scans of 100,000 rows | 125.3 ms | 26.5 ms |

Writes stay within 1.5× of SQLite. Full scans are about 5× slower, because mini-db decodes every row before checking it. The method and the rest of the numbers are in [BENCHMARKS.md](https://github.com/maitreemistry/mini-db/blob/HEAD/BENCHMARKS.md).

</details>

<br>

<a href="https://github.com/maitreemistry/go-api-gateway"><img src="assets/gateway.svg" width="100%" alt="Go API Gateway. Requests pass through the gateway and alternate between two healthy servers, skipping a third whose circuit breaker is open." /></a>

One entry point in front of many services, with a token-bucket rate limiter, round-robin load balancer and circuit breaker I wrote by hand.

`Go` `Redis` `Docker` `JWT`

<details>
<summary><b>What a request passes through</b></summary>
<br>

```mermaid
flowchart LR
  A[Request] --> B[Recovery] --> C[Stats] --> D[Logger] --> E[JWT auth]
  E --> F[Rate limiter] --> G[Router] --> H[Load balancer] --> I[Circuit breaker] --> J[Service]
```

</details>

<br>

<a href="https://github.com/maitreemistry/common-room"><img src="assets/commonroom.svg" width="100%" alt="Common Room, a real-time chat app. Chat bubbles appear one after another." /></a>

Guest sessions, chat rooms, live presence, and message history kept in Redis.

`Express.js` `React` `Socket.IO` `Redis` `Docker`

<br>

<a href="https://github.com/maitreemistry/CreditX"><img src="assets/creditx.svg" width="100%" alt="CreditX, an AI personal finance platform. Top 10 at ByteVerse Hackathon, NIT Patna." /></a>

Personalised investment suggestions, expense analysis from bank statements, welfare scheme eligibility and loan assessment.

`FastAPI` `Python` `TypeScript` `PostgreSQL` `Llama`

## Where I've worked

| When | Where | What I did |
|---|---|---|
| May to July 2026 | **JPMorgan Chase & Co.**<br>Software Engineer Program Intern | Developed an Execution Tracker in the Prime Finance division and worked on the backend systems |
| June to July 2025 | **BosLeo Technology**<br>Machine Learning Intern | Worked on ML algorithms, data analysis and predictive models |
| June to July 2024 | **Atul Limited**<br>Web Development Intern | Built responsive web applications with the development team |

## What's on the shelf

<p align="center">
  <img src="assets/stack.svg" width="100%" alt="Tea tins labelled with my tools. Languages: Java, Python, Go, JavaScript, TypeScript, C, SQL. Backend: Spring Boot, FastAPI, Node.js, Express.js, Socket.IO. Frontend: React, Next.js, HTML5, CSS3. Databases: PostgreSQL, MySQL, MongoDB, Redis. Cloud and DevOps: AWS, Docker, Jenkins, Git, GitHub. AI and ML: LangChain, FAISS, Pandas." />
</p>

## Away from the terminal

- **Co-author** of *Words of the Silent Souls*, published October 2024
- **GATE CS 2026** qualified, AIR 7514
- **JPMorganChase Code for Good** participant, Mumbai 2025
- **ISC school topper**, 2023
- Part of **ACM-PDEU**, **CSI-PDEU** and **Encode-PDEU**

## Pick your own path

You are on the root page. Open the branch that sounds like you.

<details>
<summary><b>I'm hiring</b></summary>
<blockquote>
<details>
<summary>for backend</summary>
<blockquote>Start with <a href="https://github.com/maitreemistry/go-api-gateway">go-api-gateway</a>, then <a href="https://github.com/maitreemistry/mini-db">mini-db</a>. Java and Spring Boot are my other home.</blockquote>
</details>
<details>
<summary>for full stack</summary>
<blockquote><a href="https://github.com/maitreemistry/common-room">common-room</a> covers React, Express and Redis. <a href="https://github.com/maitreemistry/CreditX">CreditX</a> pairs TypeScript with FastAPI.</blockquote>
</details>
<details>
<summary>and I'd like to talk</summary>
<blockquote><a href="https://www.linkedin.com/in/maitree-mistry-1927392b8">LinkedIn</a> is the best place.</blockquote>
</details>
</blockquote>
</details>

<details>
<summary><b>I like knowing how things work</b></summary>
<blockquote>
<details>
<summary>databases</summary>
<blockquote>Watch a B+ tree split, one insert at a time, in the <a href="https://github.com/maitreemistry/mini-db#how-b-tree-splits-work">mini-db README</a>.</blockquote>
</details>
<details>
<summary>networks</summary>
<blockquote>See the pieces inside a gateway in <a href="https://github.com/maitreemistry/go-api-gateway">go-api-gateway</a>.</blockquote>
</details>
</blockquote>
</details>

<details>
<summary><b>I'm here for the poetry</b></summary>
<blockquote>Look for <i>Words of the Silent Souls</i>, or say hello <a href="https://x.com/maitree_mistry">on X</a>.</blockquote>
</details>

<details>
<summary><b>Show me the GitHub stats</b></summary>
<br>
<p align="center">
  <img src="https://streak-stats.demolab.com/?user=maitreemistry&background=21152B&border=21152B&ring=EDA74F&fire=F08BAE&currStreakLabel=EDA74F&currStreakNum=F6E6E4&sideNums=F6E6E4&sideLabels=BBA3C2&dates=BBA3C2&stroke=4C3560" alt="GitHub streak" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=maitreemistry&layout=compact&langs_count=8&bg_color=21152B&title_color=EDA74F&text_color=F6E6E4&hide_border=true" alt="Top languages" />
  <img src="https://github-readme-stats.vercel.app/api?username=maitreemistry&show_icons=true&bg_color=21152B&title_color=EDA74F&text_color=F6E6E4&icon_color=F08BAE&hide_border=true" alt="GitHub stats" />
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=maitreemistry&bg_color=21152B&color=BBA3C2&line=EDA74F&point=F08BAE&area=true&hide_border=true" width="100%" alt="Contribution graph" />
</p>
</details>

<br>

<p align="center">
  <img src="assets/footer.svg" width="100%" alt="Learning never stops and neither does innovation." />
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=maitreemistry&label=cups%20poured%20for%20visitors&color=EDA74F&style=flat" alt="Profile views" />
</p>
