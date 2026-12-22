;; Usage, depuis un clone de Palomar : java -cp 'src:resources:LIBS/*' clojure.main palomar.clj corpus.json sorties.json
(require '[clojure.data.json :as json] '[palomar.api :as p])
(let [[in out] *command-line-args*
      {:strs [notices]} (json/read-str (slurp in))
      champ  #(let [d (:detail % %)] (or (:loss/source-field d) (:source-field d)))
      passe  (fn [from to opts source]
               (let [{:keys [records]} (p/pivot from opts source)
                     {:keys [output loss]} (p/export to records {})
                     a (p/audit {:from from :to to :source source :opts opts})]
                 {:sortie output
                  :notices (count records)
                  :pertes (vec (for [l loss] {:champ (str (champ l)) :arete (str (get-in l [:detail :loss/edge]))
                                              :brut (pr-str (dissoc l :subject))}))
                  :audit (str (p/audit-verdict a))
                  :inventes (pr-str (:invented a))}))]
  (spit out (json/write-str
             (vec (for [{:strs [ark intermarc dc]} notices]
                    {:ark ark :V2 (passe :intermarc :dc {} intermarc) :V3 (passe :dc :mods {:record-id (keyword "bnf" (last (.split ark "/")))} dc)}))
             :escape-unicode false :escape-slash false :indent true)))
(shutdown-agents)
