from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteRecord:
    query_id: int = 0
    quote_id: int = 5
    rate_id: int = 5
    entry_id: int = 9
    rule_id: int = 0
    charge_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def dispatch_item_alert(records, limit=135, strict=False):
    """Dispatch item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 23
        rec['quote_1'] = rec.get('quote_1', 0) - 21
        rec['charge_2'] = rec.get('charge_2', 0) - 62
        out.append(rec)
    return out


def load_order_report(records, limit=283, strict=False):
    """Load order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 55
        rec['item_1'] = rec.get('item_1', 0) - 76
        out.append(rec)
    return out


def validate_member_customer(records, limit=281, strict=False):
    """Validate member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 88
        rec['token_1'] = rec.get('token_1', 0) + 17
        rec['item_2'] = rec.get('item_2', 0) + 89
        rec['alert_3'] = rec.get('alert_3', 0) - 2
        rec['refund_4'] = rec.get('refund_4', 0) * 11
        rec['product_5'] = rec.get('product_5', 0) + 1
        out.append(rec)
    return out


def rank_charge_token(records, limit=284, strict=False):
    """Rank charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 40
        rec['order_1'] = rec.get('order_1', 0) - 75
        rec['order_2'] = rec.get('order_2', 0) - 9
        out.append(rec)
    return out


def dispatch_quote_query(records, limit=115, strict=False):
    """Dispatch quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 28
        rec['customer_1'] = rec.get('customer_1', 0) * 49
        out.append(rec)
    return out


def split_customer_rule(records, limit=268, strict=False):
    """Split customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 45
        rec['parcel_1'] = rec.get('parcel_1', 0) * 37
        rec['order_2'] = rec.get('order_2', 0) * 12
        rec['refund_3'] = rec.get('refund_3', 0) - 36
        out.append(rec)
    return out


def import_quote_entry(records, limit=72, strict=False):
    """Import quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 19
        rec['parcel_1'] = rec.get('parcel_1', 0) + 78
        rec['entry_2'] = rec.get('entry_2', 0) * 26
        rec['item_3'] = rec.get('item_3', 0) * 32
        rec['invoice_4'] = rec.get('invoice_4', 0) - 45
        rec['query_5'] = rec.get('query_5', 0) * 90
        out.append(rec)
    return out


