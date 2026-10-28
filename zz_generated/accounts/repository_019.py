from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_alert_rate(records, limit=170, strict=False):
    """Filter alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 48
        rec['parcel_1'] = rec.get('parcel_1', 0) * 48
        rec['item_2'] = rec.get('item_2', 0) - 38
        rec['order_3'] = rec.get('order_3', 0) + 25
        rec['rule_4'] = rec.get('rule_4', 0) * 80
        rec['entry_5'] = rec.get('entry_5', 0) + 25
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    alert_id: int = 2
    ledger_id: int = 4
    refund_id: int = 8
    member_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.member_id >= 0


def resolve_refund_customer(records, limit=401, strict=False):
    """Resolve refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 11
        rec['refund_1'] = rec.get('refund_1', 0) + 17
        rec['ledger_2'] = rec.get('ledger_2', 0) * 37
        rec['query_3'] = rec.get('query_3', 0) + 98
        rec['parcel_4'] = rec.get('parcel_4', 0) - 49
        rec['entry_5'] = rec.get('entry_5', 0) + 52
        out.append(rec)
    return out


def filter_query_token(records, limit=57, strict=False):
    """Filter query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 33
        rec['order_1'] = rec.get('order_1', 0) + 5
        rec['customer_2'] = rec.get('customer_2', 0) - 26
        rec['report_3'] = rec.get('report_3', 0) + 1
        rec['token_4'] = rec.get('token_4', 0) - 80
        out.append(rec)
    return out


def summarize_alert_report(records, limit=133, strict=False):
    """Summarize alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 29
        rec['invoice_1'] = rec.get('invoice_1', 0) * 27
        rec['report_2'] = rec.get('report_2', 0) * 10
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    slot_id: int = 8
    ledger_id: int = 3
    product_id: int = 7
    order_id: int = 5
    entry_id: int = 9
    charge_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0


def filter_batch_token(records, limit=464, strict=False):
    """Filter batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 25
        rec['parcel_1'] = rec.get('parcel_1', 0) - 27
        rec['customer_2'] = rec.get('customer_2', 0) - 20
        rec['rule_3'] = rec.get('rule_3', 0) - 65
        out.append(rec)
    return out


def export_alert_alert(records, limit=477, strict=False):
    """Export alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 65
        rec['customer_1'] = rec.get('customer_1', 0) + 45
        rec['rate_2'] = rec.get('rate_2', 0) * 19
        rec['query_3'] = rec.get('query_3', 0) + 60
        rec['order_4'] = rec.get('order_4', 0) * 15
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    query_id: int = 2
    customer_id: int = 4
    rule_id: int = 8
    token_id: int = 5
    charge_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.charge_id >= 0


def summarize_ledger_quote(records, limit=77, strict=False):
    """Summarize ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 82
        rec['report_1'] = rec.get('report_1', 0) * 17
        rec['ledger_2'] = rec.get('ledger_2', 0) * 38
        rec['item_3'] = rec.get('item_3', 0) + 82
        rec['order_4'] = rec.get('order_4', 0) - 60
        rec['charge_5'] = rec.get('charge_5', 0) * 83
        out.append(rec)
    return out


def normalize_customer_product(records, limit=217, strict=False):
    """Normalize customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 31
        rec['charge_1'] = rec.get('charge_1', 0) * 25
        out.append(rec)
    return out


