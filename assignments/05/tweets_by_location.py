from pyspark import SparkContext


def load_stopwords():
    stopwords = set()

    with open("data/nltk_list_english_stopwords") as f:
        for word in f:
            stopwords.add(word.strip())

    return stopwords


def main():
    sc = SparkContext()
    stopwords = load_stopwords()

    raw_tweets = sc.textFile("data/tweet_sample_raw_data.txt")
    raw_tweets.take(1)

    raw_tweets_located = raw_tweets.filter(
        lambda x: x.split("\t")[0] in ["San Francisco, CA", "Chicago, IL"]
    )

    texts = raw_tweets_located.map(lambda x: x.split("\t")[2])
    texts.count()

    words = texts.map(lambda x: x.split(" "))
    words.count()

    words_filtered = words.map(lambda l: list(filter(lambda x: x not in stopwords, l)))

    texts_filtered = words_filtered.map(lambda l: " ".join(l))
    texts_filtered.saveAsTextFile("data/tweet_by_location.txt")


if __name__ == "__main__":
    main()
