# Review areas (checklist)

Activate every area relevant to the design and answer each question in it.

## A. Problem and value
- Does it solve a relevant problem? Does the problem exist in the assumed form?
- Is the expected benefit realistic? Who actually needs the solution?
- Are there simpler or cheaper existing solutions? Does the value justify the development?

## B. Requirements
- Are requirements contradictory, incomplete or ambiguous?
- Which are necessary and which merely desirable? Which cause disproportionate effort?
- Which important use cases were missed? Are requirements objectively verifiable? Is the scope appropriate?

## C. Assumptions
- Identify all material explicit and implicit assumptions. Rate each for evidence, uncertainty,
  impact if wrong, cost of checking, and a suitable validation method.
- Prioritise assumptions whose refutation would invalidate the whole concept.

## D. Architecture and technical feasibility
- Overengineering and unnecessary complexity; technical feasibility; technology dependencies
- Single points of failure; scalability and performance; interoperability
- Error handling and recovery; maintainability and extensibility; testability
- Observability and diagnosability; vendor lock-in; technical debt

## E. Security and privacy
- Attack surface; trust boundaries; permission models; abuse cases
- Privacy risks; supply-chain risks; update and patch capability; secure by design
- Relevant regulatory requirements

## F. Economics and operations
- Development effort; manufacturing cost; running cost; resource needs
- Operations and support effort; life cycle
- Dependence on single people or vendors; realistic delivery with the available resources

## G. User experience
- Usability; entry barriers; error-proneness; unnecessary interactions; accessibility
- Actual time saved; acceptance by the target group; behaviour under real conditions of use

## H. Hardware and physical products (if relevant)
- Component availability; manufacturability; mechanical robustness; tolerances
- Power budget; thermal behaviour; electronics and firmware; repairability
- Production and assembly effort; product safety; certification requirements
- Bills of materials and alternative components

## Alternatives to compare (where sensible)
1. No development / use an existing solution. 2. Minimal solution with as few components as possible.
3. Alternative architecture or a fundamentally different approach. 4. Reduced MVP to test the key
hypotheses. 5. Existing design with targeted improvements.
Compare on benefit, complexity, cost, risk and effort.

## Pre-mortem categories
Technical failure · economic failure · lack of user acceptance · organisational failure ·
security problems · underestimated operating effort.
