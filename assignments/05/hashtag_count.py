from pyspark import SparkContext


def main():
    sc = SparkContext()

    raw_tweets = sc.textFile("data/tweet_sample_raw_data.txt")
    raw_tweets.take(1)

    texts = raw_tweets.map(lambda x: x.split("\t")[2])
    texts.count()

    words = texts.flatMap(lambda x: x.split(" "))
    words.count()

    hashtags = words.filter(lambda x: x.startswith("#"))

    hashtags_kv = hashtags.map(lambda x: (x, 1))

    hashtags_count = hashtags_kv.reduceByKey(lambda x, y: x + y)
    hashtags_count.take(10)

    hashtags_sorted = hashtags_count.sortBy(lambda x: -x[1])
    hashtags_sorted.take(10)

    hashtags_output = hashtags_sorted.map(lambda x: f"{x[0]}\t{x[1]}")
    hashtags_output.saveAsTextFile("data/tweet_hashtag_count.txt")


if __name__ == "__main__":
    main()
