from pyspark import SparkContext


def main():
    sc = SparkContext()

    raw_tweets = sc.textFile("data/tweet_sample_raw_data.txt")
    raw_tweets.take(1)

    texts = raw_tweets.map(lambda x: x.split("\t")[2])
    texts.count()

    words = texts.flatMap(lambda x: x.split(" "))
    words.count()

    words_kv = words.map(lambda x: (x, 1))

    words_count = words_kv.reduceByKey(lambda x, y: x + y)
    words_count.take(10)

    words_sorted = words_count.sortBy(lambda x: -x[1])
    words_sorted.take(10)

    words_output = words_sorted.map(lambda x: f"{x[0]}\t{x[1]}")
    words_output.saveAsTextFile("data/tweet_word_count.txt")


if __name__ == "__main__":
    main()
