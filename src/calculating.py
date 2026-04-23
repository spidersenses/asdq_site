from src.constants import cqmap


class __AsdqCalculator__:
    def __init__(self) -> None:
        pass

    def _mean_of_list(self, l:list):
        n = len(l)
        if n != 0:
            return round(sum(l)/n, 2)
        return 0

    def _mean_of_dict(self, d: dict):
        return {key: self._mean_of_list(vals) for key,vals in d.items()}
    
    def __fetch_scores_for_questions(self, d: dict, questions: list):
        return [int(d.get(q, 1)) for q in questions]

    
    def __get_scores(self, d: dict):
        ques = [f"q{n}" for n in range(1,40)]
        return self.__fetch_scores_for_questions(d, ques)
    
    def __calculate_category_wise_score(self, d: dict):
        # response = {"q2": "5", "q9": "2", ...}
        # output = {"Basic Social Communication": [5, 1,..], "Affiliation": [1,2,..], ...}
        return {
            key: self.__fetch_scores_for_questions(d, ques) 
            for key, ques in cqmap.items()
        }
    
    def __calculate_avg_asdq(self, l:list):
        ls = l[0:38]
        return self._mean_of_list(ls)

    def __sci_index(self, l: list):
        ls = l[0:16]
        return self._mean_of_list(ls)
    
    def __rrb_index(self, l:list):
        ls = l[17:34]
        return self._mean_of_list(ls)

    def result(self, responses: dict):
        per_category_scores= self.__calculate_category_wise_score(responses)
        all_scores = self.__get_scores(responses)

        item_average: dict[str, float] = self._mean_of_dict(per_category_scores)
        asdq_total: float = self.__calculate_avg_asdq(all_scores)
        sci: float = self.__sci_index(all_scores)
        rrb: float = self.__rrb_index(all_scores)
        
        return {
            "scores_list": all_scores,
            "categories": item_average,
            "total": asdq_total,
            "sci": sci,
            "rrb": rrb
        }
    

ResultCalc = __AsdqCalculator__()