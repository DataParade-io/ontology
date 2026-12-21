# dataparade_question_status 

Where a Question is in its life: open, proposed (an agent filed a proposal that nobody has reviewed), answered, or dismissed. The first four values are the status values of questions.json. The status is a derived summary of the question's QuestionEvents, which are the record. A question is never deleted: it is answered or dismissed, and reopened when its answer no longer holds. Related to SlotStatus, which is the status of one slot of an interview goal: unknown is open or proposed, answered is answered, not_applicable is dismissed.

URI: https://w3id.org/dataparade/ontology/taxonomy/question-status