(use-modules (srfi srfi-1)
             (ice-9 rdelim))

; Get the key and value from an alist entry.
(define (alist-key entry) (car entry))
(define (alist-value entry) (cdr entry))

; Get a list of keys or values from an alist.
(define (alist-keys alist) (map (lambda (entry) (car entry)) alist))
(define (alist-values alist) (map (lambda (entry) (cdr entry)) alist))

; Produce a new alist excluding a certain key.
(define (alist-remove alist key)
  (define (alist-key-match key)
    (lambda (item) (equal? (alist-key item) key)))
  (filter (negate (alist-key-match key)) alist))

; Attempt to insert an initial value, or apply the update operation over the
; value if one already exists.
(define (hash-upsert! table key initial update)
  (define match (hash-ref table key))
  (if match
    (hash-set! table key (update match))
    (hash-set! table key initial)))

; reducer :: agg next -> agg
(define (reduce reducer items initial)
  (define (iter reducer agg remaining)
    (if (null? remaining)
      agg
      (iter reducer (reducer agg (car remaining)) (cdr remaining))))
  (iter reducer initial items))

(define* (group-by items #:optional key-of)
  (define result (make-hash-table))
  (for-each (lambda (item)
              (hash-upsert! result
                            (if key-of (key-of item) item)
                            (list item)
                            (lambda (value) (cons item value))))
            items)
  (hash-map->list cons result))

(define (alist-map proc alist)
  (map (lambda (entry) (proc (car entry) (cdr entry))) alist))

(define (alist-map-value proc alist)
  (alist-map (lambda (key value) (cons key (proc key value))) alist))

(define (sum items)
  (reduce + items 0))

(define (product items)
  (reduce * items 1))

(define (aggregate op alist)
  (define proc
    (case op
      ((count) (lambda (key value) (length value)))
      ((sum) (lambda (key value) (sum value)))))
  (alist-map-value proc alist))

(define (sort-on items lookup)
  (sort items (lambda (a b) (< (lookup a) (lookup b)))))

(define (read-lines)
  (unfold eof-object?
          (lambda (x) x)
          (lambda (last) (read-line))
          (read-line)))

(define inputs (map string->number (read-lines)))

(define (part-1)
  (define counts (aggregate 'count (group-by inputs)))
  (define sorted-counts (reverse (sort-on counts alist-value)))
  (product (alist-keys (take sorted-counts 3))))

(display "Part 1: ")
(display (part-1))
(newline)

(define (part-2)
  (define counts (aggregate 'count (group-by inputs)))
  (define sorted-counts (sort-on counts alist-value))
  (product (alist-keys (take sorted-counts 3))))

(display "Part 2: ")
(display (part-2))
(newline)
